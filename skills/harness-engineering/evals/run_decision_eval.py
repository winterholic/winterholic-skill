#!/usr/bin/env python3
"""harness-engineering 의사결정 품질 평가 실행기.

decision-quality/<case>/ (prompt.md + graders/rubric.md) 를 `claude plugin eval` 로 돌린다.
기본 ablation with-without 이라 '스킬 없음(A)' 대비 차이가 함께 나온다.
기존 스킬(B)과 개정 스킬(C)은 --variant 를 바꿔 각각 돌리고 summary 를 비교한다.

사용:
  python3 evals/run_decision_eval.py --variant <skill dir> --label new --out <dir> \
      [--split dev|holdout|all] [--runs 2] [--model sonnet] [--judge-model sonnet] [-j 4] [--max-cost-usd 30]
"""
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--split", default="dev")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--judge-model", default="sonnet")
    ap.add_argument("-j", type=int, default=4)
    ap.add_argument("--max-cost-usd", default="30")
    ap.add_argument("--only", default="", help="케이스 id 접두사 필터(예: g)")
    args = ap.parse_args()

    root = Path(args.out) / f"plugin-dq-{args.label}"
    if root.exists():
        shutil.rmtree(root)
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text(json.dumps(
        {"name": "he-dq", "version": "0.0.1", "description": "decision quality eval target"}))
    shutil.copytree(args.variant, root / "skills" / "harness-engineering",
                    ignore=shutil.ignore_patterns("evals", "scripts"))
    n = 0
    for case in sorted((HERE / "decision-quality").iterdir()):
        if not (case / "prompt.md").exists():
            continue
        text = (case / "prompt.md").read_text()
        split = re.search(r"tags: \[(\w+)\]", text).group(1)
        if args.only and not case.name.startswith(args.only):
            continue
        if args.split != "all" and split != args.split:
            continue
        shutil.copytree(case, root / "evals" / case.name)
        p = root / "evals" / case.name / "prompt.md"
        p.write_text(re.sub(r"^runs: \d+", f"runs: {args.runs}", p.read_text(), flags=re.M))
        n += 1
    out_json = Path(args.out) / f"dq-{args.label}-raw.json"
    cmd = ["claude", "plugin", "eval", str(root), "--ablation", "with-without", "--trust-plugin",
           "--no-publish", "--model", args.model, "--judge-model", args.judge_model,
           "-j", str(args.j), "--threshold", "0", "--max-cost-usd", str(args.max_cost_usd),
           "--json", str(out_json)]
    subprocess.run(cmd, check=False)
    raw = json.loads(out_json.read_text())
    rows = []
    for c in raw["cases"]:
        arm = {}
        for name, runs in c["arms"].items():
            ok = [r for r in runs if not r.get("error")]
            arm[name] = {"pass": sum(r["passed"] for r in ok), "runs": len(ok),
                         "mean_score": round(sum(r["score"] for r in ok) / len(ok), 3) if ok else None,
                         "mean_turns": round(sum(r.get("turns", 0) for r in ok) / len(ok), 1) if ok else None,
                         "cost": round(sum(r.get("costUsd") or 0 for r in ok), 4)}
        rows.append({"id": c["name"], **{k: v for k, v in arm.items()}})

    def tot(armname):
        rs = [r[armname] for r in rows if armname in r]
        p = sum(x["pass"] for x in rs)
        t = sum(x["runs"] for x in rs)
        return {"pass": p, "runs": t, "rate": round(p / t, 3) if t else None,
                "cost": round(sum(x["cost"] for x in rs), 3)}
    summary = {"label": args.label, "model": args.model, "judge": args.judge_model, "split": args.split,
               "cases": n, "with": tot("with"), "without": tot("without"),
               "cost_usd": raw.get("costUsd"), "claude_version": raw.get("claudeVersion"), "rows": rows}
    (Path(args.out) / f"dq-{args.label}-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
