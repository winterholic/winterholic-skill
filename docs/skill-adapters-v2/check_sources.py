"""Read-only audit of recorded local Git snapshots, not an installer."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = Path(__file__).with_name("source-review.json")


def audit(data, lookup, guide_exists):
    errors = []
    rows = data["records"]
    if len(rows) != 25 or len({r["path"] for r in rows}) != 25:
        errors.append("expected 25 unique paths")
    if sum(r["disposition"] == "PRESERVE" for r in rows) != 23:
        errors.append("expected 23 preserved paths")
    for r in rows:
        path = r["path"]
        if r["install_approved"] or r["acceptance"] != "NOT_RUN":
            errors.append(f"{path}: unexpected approval")
        if not guide_exists(r["guide"]):
            errors.append(f"{path}: guide missing")
        if r["disposition"] == "PRESERVE":
            if lookup(path) != r["baseline_tree"]:
                errors.append(f"{path}: preserved subtree differs")
            if lookup(path + "/SKILL.md") != r["baseline_skill"]:
                errors.append(f"{path}: preserved SKILL differs")
        elif r["disposition"] == "LOCAL_REVISED":
            if not lookup(path + "/SKILL.md"):
                errors.append(f"{path}: local skill missing")
        else:
            errors.append(f"{path}: unknown disposition")
    return errors


def main():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    def lookup(path):
        result = subprocess.run(["git", "rev-parse", "--verify", f"HEAD:{path}"],
                                cwd=ROOT, capture_output=True, text=True)
        return result.stdout.strip() if result.returncode == 0 else None

    errors = audit(data, lookup, lambda path: (MANIFEST.parent / path).is_file())
    if errors:
        print("\n".join(errors))
        return 1
    print("25 records; 23 preserved subtrees match HEAD; no installation approvals")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
