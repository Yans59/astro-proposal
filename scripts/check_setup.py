#!/usr/bin/env python3
"""Cross-check a deadline, a redshift interval, or a time request. Python 3.9+."""

import argparse
from datetime import datetime, timezone
from decimal import Decimal, localcontext
from fractions import Fraction
import re
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def number(text):
    """Read a finite decimal exactly, bounding exponents before expanding them."""
    if len(text) > 64 or not re.fullmatch(r"[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d{1,4})?", text):
        raise ValueError(f"expected a finite decimal number, got {text!r}")
    value = Decimal(text)
    if abs(value.as_tuple().exponent) > 256:
        raise ValueError("decimal exponent out of range")
    return Fraction(value)


def display(value, digits=None):
    # Hour totals terminate. Only band endpoints may need rounding.
    with localcontext() as ctx:
        ctx.prec = digits or len(str(abs(value.numerator))) + value.denominator.bit_length()
        text = format(Decimal(value.numerator) / Decimal(value.denominator), "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def deadline(args):
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d(?:Z|[+-]\d\d:[0-5]\d)?", args.when):
        raise ValueError("use YYYY-MM-DDTHH:MM with optional ±HH:MM or Z")
    dt = datetime.fromisoformat(args.when.replace("Z", "+00:00"))
    source, local = ZoneInfo(args.zone), ZoneInfo(args.local)
    wall = dt.replace(tzinfo=None)
    # A gap has no UTC instant that round-trips. A fold has two.
    instants = set()
    for fold in (0, 1):
        utc = wall.replace(tzinfo=source, fold=fold).astimezone(timezone.utc)
        back = utc.astimezone(source)
        if back.replace(tzinfo=None) == wall:
            instants.add(utc)
    if not instants:
        raise ValueError(f"nonexistent civil time in {source}")
    if dt.tzinfo is not None:
        instants.intersection_update([dt.astimezone(timezone.utc)])
        if not instants:
            raise ValueError(f"offset does not match {source} at this time")
    if len(instants) > 1:
        raise ValueError(f"ambiguous civil time in {source}, append its ±HH:MM offset")
    utc = instants.pop()
    original, converted = utc.astimezone(source), utc.astimezone(local)
    print(f"source={original.isoformat()} [{source}]")
    print(f"utc={utc.isoformat()}")
    print(f"local={converted.isoformat()} [{local}]")


def interval(lo, hi):
    return f"[{display(lo, 18)}, {display(hi, 18)}]"


def band(args):
    rest, zmin, zmax = map(number, (args.rest, args.z_min, args.z_max))
    if rest <= 0 or not -1 < zmin <= zmax:
        raise ValueError("require REST > 0 and -1 < Z_MIN <= Z_MAX")
    if args.kind == "freq":
        lo, hi = rest / (1 + zmax), rest / (1 + zmin)
    else:
        lo, hi = rest * (1 + zmin), rest * (1 + zmax)
    covered = []
    for left, right in sorted(tuple(map(number, w)) for w in args.window):
        if not 0 < left < right:
            raise ValueError("each window must satisfy 0 < LO < HI")
        left, right = max(left, lo), min(right, hi)
        if left > right:
            continue
        if covered and left <= covered[-1][1]:
            covered[-1] = (covered[-1][0], max(covered[-1][1], right))
        else:
            covered.append((left, right))
    status = "full" if covered == [(lo, hi)] else "partial" if covered else "none"
    print(f"kind={args.kind}")
    print(f"observed={interval(lo, hi)}")
    print(f"coverage={status}")
    print("covered=" + (", ".join(interval(a, b) for a, b in covered) or "none"))


def time_budget(args):
    shared = number(args.shared)
    cap = number(args.cap) if args.cap is not None else None
    if shared < 0 or (cap is not None and cap <= 0):
        raise ValueError("shared hours must be nonnegative and the cap must be positive")
    net = overhead = 0
    for count, hours, extra in args.block:
        if len(count) > 64 or not count.isdecimal() or int(count) < 1:
            raise ValueError("COUNT must be a positive integer")
        hours, extra = number(hours), number(extra)
        if hours <= 0 or extra < 0:
            raise ValueError("require NET_H > 0 and OVERHEAD_H >= 0")
        net += int(count) * hours
        overhead += int(count) * extra
    total = net + overhead + shared
    print(f"net_h={display(net)}")
    print(f"block_overhead_h={display(overhead)}")
    print(f"shared_h={display(shared)}")
    print(f"total_h={display(total)}")
    if cap is not None:
        status = "exceeded" if total > cap else "equal" if total == cap else "below"
        print(f"cap_h={display(cap)}")
        print(f"remaining_h={display(cap - total)}")
        print(f"cap_status={status}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(required=True)
    d = commands.add_parser("deadline", help="convert a civil time using IANA zones",
                            description="Append ±HH:MM to disambiguate repeated times.")
    d.add_argument("when", metavar="YYYY-MM-DDTHH:MM")
    d.add_argument("zone", metavar="IANA_ZONE")
    d.add_argument("--local", default="Asia/Shanghai", help="default: Asia/Shanghai")
    d.set_defaults(run=deadline)
    b = commands.add_parser("band", help="check observed range against usable windows",
                            description="Use consistent units and frame. Closed windows. "
                            "Exact comparisons, displayed to 18 significant digits.")
    b.add_argument("kind", choices=("freq", "wave"))
    for key in ("rest", "z_min", "z_max"):
        b.add_argument(key, metavar=key.upper())
    b.add_argument("--window", nargs=2, action="append", required=True, metavar=("LO", "HI"))
    b.set_defaults(run=band)
    t = commands.add_parser("time", help="total repeated blocks and shared overhead in hours",
                            description="Count each block's net time and overhead COUNT times. "
                            "Add --shared once to the overall total.")
    t.add_argument("--block", nargs=3, action="append", required=True,
                   metavar=("COUNT", "NET_H", "OVERHEAD_H"))
    t.add_argument("--shared", default="0", metavar="H")
    t.add_argument("--cap", metavar="H")
    t.set_defaults(run=time_budget)
    args = parser.parse_args()
    try:
        args.run(args)
    except (ValueError, ArithmeticError, ZoneInfoNotFoundError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
