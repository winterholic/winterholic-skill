#!/usr/bin/env python3
"""Educational single-compartment caffeine estimate, not a medical safety test.
Times refer to the most recent occurrence at or before the bedtime clock time.
For earlier days, use --doses with HH:MM@N=mg (N extra days before that occurrence).
"""
import argparse
import math
import sys
from datetime import datetime, timedelta


def number(value, *, positive=False):
    value = float(value)
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise ValueError('expected finite positive number' if positive else 'expected finite nonnegative number')
    return value


def parse_time(value):
    return datetime.strptime(value.strip(), '%H:%M').replace(year=2000, month=1, day=2)


def parse_doses(text):
    doses = []
    for part in text.split(','):
        if not part.strip():
            continue
        clock, mg = part.split('=')
        clock, sep, days = clock.strip().partition('@')
        extra_days = int(days) if sep else 0
        if not 0 <= extra_days <= 365:
            raise ValueError('extra days must be between 0 and 365')
        doses.append((parse_time(clock) - timedelta(days=extra_days), number(mg)))
    if not doses:
        raise ValueError('at least one dose required')
    return doses


def elapsed_hours(t, when):
    # Compare clock times first, then honor explicitly specified earlier days.
    clock = t.replace(year=when.year, month=when.month, day=when.day)
    days = (parse_time('00:00').date() - t.date()).days
    elapsed = (when - clock).total_seconds() / 3600
    return (elapsed % 24) + 24 * days


def remaining_at(doses, when, half_life_h):
    half = number(half_life_h, positive=True)
    return sum(number(mg) * 0.5 ** (elapsed_hours(t, when) / half) for t, mg in doses)


def cutoff_time(bedtime, threshold_mg, half_life_h, dose_mg):
    threshold = number(threshold_mg, positive=True)
    half = number(half_life_h, positive=True)
    dose = number(dose_mg)
    hours = 0 if dose <= threshold else half * (math.log2(dose) - math.log2(threshold))
    return bedtime - timedelta(hours=hours)


def main():
    ap = argparse.ArgumentParser(description='카페인 잔류량 교육용 추정 (의학적 안전 판정 아님)')
    ap.add_argument('--doses', required=True, help='HH:MM=mg,HH:MM@N=mg; 취침 이전 가장 최근 시각, @N은 추가 N일 전')
    ap.add_argument('--bedtime', required=True, help='HH:MM')
    ap.add_argument('--halflife', type=float, default=5.5)
    ap.add_argument('--threshold', type=float, default=50.0, help='가상 비교 목표 mg, 의학적 상한 아님')
    ap.add_argument('--ref-dose', type=float, default=150.0)
    args = ap.parse_args()
    try:
        doses = parse_doses(args.doses)
        bedtime = parse_time(args.bedtime)
        total = remaining_at(doses, bedtime, args.halflife)
        cutoff = cutoff_time(bedtime, args.threshold, args.halflife, args.ref_dose)
    except (ValueError, OverflowError) as exc:
        ap.error(str(exc))
    print(f'반감기 가정: {args.halflife:g} h; 입력된 섭취량 합계: {sum(mg for _, mg in doses):.1f} mg')
    for t, mg in doses:
        print(f'취침 {elapsed_hours(t, bedtime):.2f}시간 전 {mg:g} mg → 추정 {remaining_at([(t, mg)], bedtime, args.halflife):.1f} mg')
    print(f'취침 시 추정 잔류량: {total:.1f} mg; 가상 비교 목표: {args.threshold:g} mg (의학적 상한 아님)')
    print(f'단일 {args.ref_dose:g} mg 가정에서 목표 도달에 필요한 시간: {(bedtime-cutoff).total_seconds()/3600:.2f} h')
    print('실제 수면 영향·안전성·개인별 권고 시각을 판정하지 않습니다. 입력하지 않은 과거 섭취량은 제외됩니다.')


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    main()
