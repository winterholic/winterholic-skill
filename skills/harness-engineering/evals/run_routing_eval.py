#!/usr/bin/env python3
"""harness-engineering 라우팅(발동) 평가 실행기.

`claude plugin eval` 위에서 돈다. 실행마다 격리된 설정으로 지정 플러그인만 로드되므로,
실제 사용 환경의 경쟁을 흉내 내려고 인접 스킬(competitors)을 같은 플러그인에 함께 넣는다.

사용:
  python3 evals/run_routing_eval.py --variant <harness-engineering 디렉터리> \
      --label new --out <작업 디렉터리> [--competitors-root ~/.claude/skills] \
      [--split dev|holdout|all] [--runs 2] [--model sonnet] [-j 4] [--max-cost-usd 20]

결과: <out>/<label>-summary.json (TP/FP/TN/FN, precision, recall, 케이스별 발동률)
주의: 실행 비용이 든다(사용자 자격 증명). 비용 상한은 --max-cost-usd 로 건다.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# 실제 목록에서 harness-engineering 과 의미가 겹치는 스킬만 고른다. 경계 사례의 정답이 이 스킬들이다.
DEFAULT_COMPETITORS = [
    "skill-creator", "skills-estimate", "agentic-architecture", "agent-delegation",
    "config-gc", "skill-comply", "handoff", "prompt-caching-strategy",
    "verification-before-completion", "loop-design-check",
]
FIRES = """---
type: tool_used
tool: Skill
input_match: '"skill"\\s*:\\s*"(?:[\\w-]+:)?harness-engineering"'
min: {min}
{max_line}---
"""


def build(args, cases):
    root = Path(args.out) / f"plugin-{args.label}"
    if root.exists():
        shutil.rmtree(root)
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text(json.dumps(
        {"name": "he-eval", "version": "0.0.1", "description": "routing eval target"}))
    skills = root / "skills"
    skills.mkdir()
    shutil.copytree(args.variant, skills / "harness-engineering",
                    ignore=shutil.ignore_patterns("evals", "scripts", "references"))
    # references 는 발동 판정과 무관하고 크기만 늘리므로 빈 디렉터리로 둔다.
    (skills / "harness-engineering" / "references").mkdir(exist_ok=True)
    croot = Path(args.competitors_root).expanduser()
    missing = []
    for name in args.competitors:
        src = croot / name / "SKILL.md"
        if not src.exists():
            missing.append(name)
            continue
        (skills / name).mkdir()
        shutil.copy(src, skills / name / "SKILL.md")
    for c in cases:
        d = root / "evals" / c["id"]
        (d / "graders").mkdir(parents=True)
        (d / "prompt.md").write_text(
            f"---\nruns: {args.runs}\nmax_turns: 3\nallowed_tools: [Read, Glob, Grep, Skill]\ntags: [{c['split']}, {c['kind']}]\n---\n{c['q']}\n")
        if c["expect"] == "trigger":
            g = FIRES.format(min=1, max_line="")
        else:
            g = FIRES.format(min=0, max_line="max: 0\n")
        (d / "graders" / "fires.md").write_text(g)
    return root, missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--competitors-root", default="~/.claude/skills")
    ap.add_argument("--competitors", nargs="*", default=DEFAULT_COMPETITORS)
    ap.add_argument("--split", default="dev")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("-j", type=int, default=4)
    ap.add_argument("--max-cost-usd", default="20")
    ap.add_argument("--build-only", action="store_true")
    ap.add_argument("--recompute", action="store_true", help="실행 없이 기존 raw.json 으로 집계만 다시")
    args = ap.parse_args()

    cases = []
    for f in sorted((HERE / "routing").glob("*.jsonl")):
        cases += [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
    if args.split != "all":
        cases = [c for c in cases if c["split"] == args.split]
    root, missing = (None, []) if args.recompute else build(args, cases)
    if missing:
        print("경쟁 스킬 없음(건너뜀):", ", ".join(missing), file=sys.stderr)
    if args.build_only:
        print(root)
        return
    out_json = Path(args.out) / f"{args.label}-raw.json"
    if args.recompute:
        return summarize(args, cases, missing, out_json)
    cmd = ["claude", "plugin", "eval", str(root), "--ablation", "none", "--trust-plugin",
           "--no-publish", "--model", args.model, "-j", str(args.j), "--threshold", "0",
           "--max-cost-usd", str(args.max_cost_usd), "--json", str(out_json)]
    print(" ".join(cmd), file=sys.stderr)
    subprocess.run(cmd, check=False)
    summarize(args, cases, missing, out_json)


def summarize(args, cases, missing, out_json):
    raw = json.loads(out_json.read_text())
    expect = {c["id"]: c for c in cases}
    tp = fp = tn = fn = 0
    per = []
    for case in raw["cases"]:
        c = expect[case["name"]]
        runs = case["arms"].get("with", [])
        fired = 0
        valid = 0
        for r in runs:
            # 발동 판정은 초반 턴에서 끝나므로 턴 상한 도달 실행도 grader 가 채점했으면 유효로 센다.
            err = str(r.get("error") or "")
            if (err and "maximum number of turns" not in err) or not r.get("graders"):
                continue
            valid += 1
            g = r["graders"][0]
            did_fire = g["passed"] if c["expect"] == "trigger" else not g["passed"]
            fired += did_fire
            if c["expect"] == "trigger":
                tp += did_fire
                fn += not did_fire
            else:
                fp += did_fire
                tn += not did_fire
        per.append({"id": c["id"], "kind": c["kind"], "lang": c["lang"], "expect": c["expect"],
                    "fired": fired, "runs": valid})
    summary = {
        "label": args.label, "model": args.model, "split": args.split, "runs_per_case": args.runs,
        "competitors": [n for n in args.competitors if n not in missing],
        "TP": tp, "FP": fp, "TN": tn, "FN": fn,
        "precision": round(tp / (tp + fp), 3) if tp + fp else None,
        "recall": round(tp / (tp + fn), 3) if tp + fn else None,
        "cost_usd": raw.get("costUsd"), "claude_version": raw.get("claudeVersion"),
        "cases": per,
    }
    (Path(args.out) / f"{args.label}-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k != "cases"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
