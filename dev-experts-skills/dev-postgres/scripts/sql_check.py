"""Heuristic SQL smell detector; findings are review candidates, not plan proof.
Exit 0: scan complete, no findings; 1: findings; 2: incomplete scan/usage error.
Scans .sql and .py text; a no-argument demo is not a test of real files.
"""
from __future__ import annotations

import os
import re
import sys

CHECKS = [
    ('Q4', re.compile(r'\bOFFSET\s+(\d{3,}|[:%$@]?\w*offset\w*)', re.I), 'deep OFFSET candidate; compare keyset and actual plan'),
    ('QS', re.compile(r'\bSELECT\s+\*\s+FROM\b', re.I), 'SELECT * candidate; check required fields and actual cost'),
    ('QL', re.compile(r"\b(I?LIKE)\s+'%", re.I), 'leading wildcard; check search intent, index/operator support and plan'),
    ('Q3', re.compile(r'\bWHERE\b[^;]{0,200}?\b(date|lower|upper|trunc|to_char)\s*\(\s*\w+[\w.]*\s*\)\s*[=<>]', re.I | re.S), 'function on column candidate; check expression index, semantics and plan'),
    ('Q3', re.compile(r'\bWHERE\b[^;]{0,200}?\w+::\w+\s*[=<>]', re.I | re.S), 'cast on column candidate; check types, semantics and plan'),
]


def scan_text(text: str, label: str) -> list[str]:
    findings = []
    lines = text.splitlines()
    for code, pattern, msg in CHECKS:
        for m in pattern.finditer(text):
            line_no = text.count('\n', 0, m.start()) + 1
            if line_no <= len(lines) and 'sql-ok:' in lines[line_no - 1]:
                continue
            findings.append(f'{label}:{line_no}: [{code}] {msg}')
    return sorted(set(findings))


def extract_sql_from_py(source: str) -> str:
    """Whole-file heuristic, not a Python or SQL parser."""
    return source


def iter_files(paths: list[str]) -> list[str]:
    out = []
    def onerror(exc):
        raise exc
    for p in paths:
        if os.path.isdir(p):
            found = []
            for root, _dirs, files in os.walk(p, onerror=onerror):
                found.extend(os.path.join(root, f) for f in files if f.endswith(('.sql', '.py')))
            if not found:
                raise ValueError(f'no .sql/.py files in {p}')
            out.extend(found)
        elif os.path.isfile(p) and p.endswith(('.sql', '.py')):
            out.append(p)
        else:
            raise ValueError(f'missing or unsupported file: {p}')
    return sorted(set(out))


DEMO = "SELECT * FROM candles WHERE date(ts) = '2026-06-11';\nSELECT code FROM candles ORDER BY base_date LIMIT 50 OFFSET 100000;\n"


def main(argv: list[str]) -> int:
    if not argv:
        print('demo mode (not a scan of user files):')
        for finding in scan_text(DEMO, '<demo>'):
            print('  ' + finding)
        return 0
    try:
        paths = iter_files(argv)
    except (OSError, ValueError) as exc:
        print(f'incomplete scan: {exc}', file=sys.stderr)
        return 2
    total, errors = 0, 0
    for path in paths:
        try:
            with open(path, encoding='utf-8') as f:
                content = f.read()
        except (OSError, UnicodeError) as exc:
            print(f'incomplete scan: {path}: {exc}', file=sys.stderr)
            errors += 1
            continue
        if path.endswith('.py'):
            content = extract_sql_from_py(content)
        for finding in scan_text(content, path):
            print(finding)
            total += 1
    print(f'total: {total} finding(s); {errors} unreadable file(s)')
    return 2 if errors else (1 if total else 0)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
