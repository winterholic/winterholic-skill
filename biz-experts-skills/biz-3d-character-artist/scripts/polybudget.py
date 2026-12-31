#!/usr/bin/env python3
"""Illustrative per-mesh triangle ranges, not validated platform budgets."""
import argparse

TIERS = {'mobile': (5000,15000), 'pc_npc': (30000,50000), 'aaa_hero': (80000,120000)}


def nonnegative_int(value):
    try:
        n=int(value.replace(',',''))
    except ValueError:
        raise argparse.ArgumentTypeError('expected a nonnegative integer') from None
    if n<0:
        raise argparse.ArgumentTypeError('expected a nonnegative integer')
    return n


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('tier',nargs='?',choices=[*TIERS,'check'])
    p.add_argument('tris',nargs='?',type=nonnegative_int)
    p.add_argument('--instances',type=nonnegative_int,default=1)
    p.add_argument('--max-tris',type=nonnegative_int,help='explicit per-mesh limit; exceeding it returns 1')
    a=p.parse_args(argv)
    if a.instances<1:p.error('--instances must be positive')
    if a.tier is None:
        if a.tris is not None or a.max_tris is not None:p.error('tier and triangle count required')
        for name,(lo,hi) in TIERS.items():print(f'{name}: {lo:,}–{hi:,} illustrative tris')
        return 0
    if a.tris is None:p.error('triangle count required')
    if a.tier=='check':
        print('Illustrative ranges:',', '.join(n for n,(lo,hi) in TIERS.items() if lo<=a.tris<=hi) or 'none')
    else:
        lo,hi=TIERS[a.tier]
        verdict='below illustrative range' if a.tris<lo else 'above illustrative range' if a.tris>hi else 'inside illustrative range'
        print(f'{a.tier}: {a.tris:,} tris — {verdict} (not performance acceptance)')
    print(f'Estimated submitted base triangles (before passes/culling/LOD): {a.tris*a.instances:,}')
    if a.max_tris is not None:
        print('Explicit per-mesh triangle limit:', 'EXCEEDED' if a.tris>a.max_tris else 'within limit (not performance acceptance)')
        return int(a.tris>a.max_tris)
    return 0

if __name__=='__main__':raise SystemExit(main())
