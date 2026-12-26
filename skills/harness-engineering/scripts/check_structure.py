#!/usr/bin/env python3
"""harness-engineering 스킬 구조 검사.

문서 품질 점수가 아니라 '라이브러리가 실제로 도달 가능하고 서로 맞물리는가'만 본다.
- 링크(마크다운 상대 링크, [[slug]] 위키 링크)가 실재 파일로 해석되는가
- 활성 reference 가 INDEX 계층(INDEX.md + references/**/_INDEX.md)에서 도달 가능한가
- frontmatter 필수 필드, status 값, superseded_by 대상 실재
- 초기 컨텍스트 비용(description 길이, SKILL.md 크기)
- 공개 저장소 유출 패턴(/Users/<이름>, 이메일)

사용: python3 scripts/check_structure.py [skill_dir] [--json out.json]
종료 코드: FAIL 이 하나라도 있으면 1.
"""
import json
import os
import re
import sys
from pathlib import Path

REQUIRED = ["name", "topic", "category", "added", "status"]
STATUS_OK = re.compile(r"^(active|partial|unverified|stale|superseded|historical|revised-\d{4}-\d{2}-\d{2})$")
MD_LINK = re.compile(r"\]\(([^)#\s]+\.md)(#[^)]*)?\)")
WIKI = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
# 공개 저장소 유출 검사. 개인 도메인 같은 추가 패턴은 저장소에 쓰지 말고 환경변수로 준다.
LEAK = [re.compile(r"/Users/[a-z][a-z0-9_-]+/")] + [
    re.compile(x) for x in os.environ.get("HE_LEAK_PATTERNS", "").split(",") if x.strip()]
# 이 값 이상이면 경고: 모든 세션에 상주하는 비용이라 상한을 둔다.
DESC_WARN = 1024
SKILL_BODY_WARN = 12000


def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    fm = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = re.sub(r"\s+#.*$", "", m.group(2)).strip().strip('"')
    return fm


def main():
    args = sys.argv[1:]
    out_json = None
    if "--json" in args:
        i = args.index("--json")
        out_json = args[i + 1]
        del args[i:i + 2]
    root = Path(args[0] if args else Path(__file__).resolve().parent.parent).resolve()
    refs_dir = root / "references"
    md_files = sorted(p for p in root.rglob("*.md") if "evals" not in p.relative_to(root).parts[:1])
    refs = [p for p in sorted(refs_dir.rglob("*.md")) if not p.name.startswith("_")]
    by_slug = {}
    for p in refs:
        by_slug.setdefault(p.stem, []).append(p)

    fails, warns = [], []
    graph = {p: set() for p in md_files}

    def resolve_wiki(src, target):
        t = target.strip()
        cand = (root / t).with_suffix(".md") if not t.endswith(".md") else root / t
        if cand.exists():
            return cand.resolve()
        hits = by_slug.get(Path(t).stem)
        if hits and len(hits) == 1:
            return hits[0].resolve()
        return None

    for p in md_files:
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(root)
        body = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.S))
        for m in MD_LINK.finditer(body):
            target = m.group(1)
            if target.startswith("http"):
                continue
            tp = (p.parent / target).resolve()
            if not tp.exists():
                fails.append(f"broken-link {rel} -> {target}")
            else:
                graph[p].add(tp)
        for m in WIKI.finditer(body):
            t = m.group(1)
            if t.strip() in ("...", "other-slug", "another-slug") or "<" in t:
                continue
            tp = resolve_wiki(p, t)
            if tp is None:
                fails.append(f"broken-wiki {rel} -> [[{t}]]")
            else:
                graph[p].add(tp)
        for pat in LEAK:
            for m in pat.finditer(text):
                fails.append(f"leak {rel}: {m.group(0)}")

    # frontmatter
    status_of = {}
    for p in refs:
        rel = p.relative_to(root)
        fm = frontmatter(p.read_text(encoding="utf-8"))
        if fm is None:
            fails.append(f"no-frontmatter {rel}")
            continue
        for k in REQUIRED:
            if not fm.get(k):
                fails.append(f"missing-field {rel}: {k}")
        st = fm.get("status", "")
        status_of[p.resolve()] = st
        if st and not STATUS_OK.match(st):
            warns.append(f"odd-status {rel}: {st}")
        if fm.get("name") and fm["name"] != p.stem:
            warns.append(f"name-mismatch {rel}: name={fm['name']}")
        sb = fm.get("superseded_by")
        if st in ("stale", "superseded") and not sb:
            fails.append(f"superseded-without-target {rel}")
        if sb and not sb.startswith("<"):
            tgt = resolve_wiki(p, sb)
            if tgt is None:
                fails.append(f"superseded-target-missing {rel} -> {sb}")

    # 도달성: INDEX.md 와 카테고리 _INDEX.md 에서 BFS
    seeds = [root / "INDEX.md"] + sorted(refs_dir.rglob("_INDEX.md"))
    seen, stack = set(), [s.resolve() for s in seeds if s.exists()]
    index_files = {s.resolve() for s in seeds if s.exists()}
    direct = set()
    for s in index_files:
        direct |= graph.get(s, set()) if s in graph else set()
    # 카테고리 _INDEX 는 상위 INDEX 에서 링크돼야 의미가 있다
    for s in index_files:
        if s.name == "_INDEX.md" and s not in graph.get((root / "INDEX.md").resolve(), set()):
            fails.append(f"category-index-unlinked {s.relative_to(root)}")
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        stack.extend(graph.get(cur, ()))
    orphans, not_direct = [], []
    for p in refs:
        rp = p.resolve()
        st = status_of.get(rp, "")
        historical = st in ("stale", "superseded", "historical")
        if rp not in seen and not historical:
            orphans.append(str(p.relative_to(root)))
        if rp not in direct and not historical and "99-sources" not in p.parts:
            not_direct.append(str(p.relative_to(root)))
    for o in orphans:
        fails.append(f"orphan {o}")
    for o in not_direct:
        warns.append(f"index-indirect-only {o}")

    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    sfm = frontmatter(skill) or {}
    m = re.search(r"^description:\s*(.*)$", skill, re.M)
    desc = m.group(1).strip() if m else ""
    body = skill.split("\n---", 1)[1] if skill.startswith("---") else skill
    if len(desc) > DESC_WARN:
        fails.append(f"description {len(desc)}자 > {DESC_WARN}")
    if len(body) > SKILL_BODY_WARN:
        warns.append(f"SKILL.md 본문 {len(body)}자 > {SKILL_BODY_WARN}")

    active = [p for p in refs if status_of.get(p.resolve(), "") not in ("stale", "superseded", "historical")]
    metrics = {
        "references_total": len(refs),
        "references_active": len(active),
        "references_by_category": {},
        "skill_md_bytes": len(skill.encode()),
        "skill_body_chars": len(body),
        "description_chars": len(desc),
        "index_bytes": (root / "INDEX.md").stat().st_size,
        "index_reachable_active": len(active) - len(orphans),
        "index_coverage_pct": round(100 * (len(active) - len(orphans)) / max(1, len(active)), 1),
        "fails": len(fails),
        "warns": len(warns),
    }
    for p in refs:
        c = p.relative_to(refs_dir).parts[0]
        metrics["references_by_category"][c] = metrics["references_by_category"].get(c, 0) + 1

    for f in fails:
        print("FAIL", f)
    for w in warns:
        print("WARN", w)
    print(json.dumps(metrics, ensure_ascii=False, indent=1))
    if out_json:
        Path(out_json).write_text(json.dumps({"metrics": metrics, "fails": fails, "warns": warns}, ensure_ascii=False, indent=1))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
