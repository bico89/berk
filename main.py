#!/usr/bin/env python3
"""EdgeFinder — sports betting EV engine."""

import argparse
from edgefinder import load_picks, render_report
from edgefinder.ev import (
    american_to_decimal,
    implied_prob,
    calculate_ev,
    wp_to_ats_prob,
    NBA_SIGMA,
)


def cmd_report(_args):
    picks = load_picks()
    print(render_report(picks))


def cmd_ev(args):
    """Quick EV calculator: given model_prob and odds."""
    ev = calculate_ev(args.prob, args.odds)
    imp = implied_prob(args.odds)
    edge = args.prob - imp
    print(f"Odds          : {args.odds:+d}")
    print(f"Decimal       : {american_to_decimal(args.odds):.4f}")
    print(f"Implied prob  : {imp * 100:.2f}%")
    print(f"Model prob    : {args.prob * 100:.2f}%")
    print(f"Edge          : {edge * 100:+.2f}pp")
    print(f"EV            : {ev * 100:+.2f}%")


def cmd_ats(args):
    """NBA ATS cover probability from game WP + spread."""
    cover = wp_to_ats_prob(args.wp, args.spread)
    ev = calculate_ev(cover, args.odds)
    print(f"Game WP       : {args.wp * 100:.1f}%")
    print(f"Spread        : -{args.spread}")
    print(f"σ             : {NBA_SIGMA}")
    print(f"Cover prob    : {cover * 100:.2f}%")
    print(f"Odds          : {args.odds:+d}")
    print(f"EV            : {ev * 100:+.2f}%")


def main():
    ap = argparse.ArgumentParser(description="EdgeFinder EV engine")
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("report", help="Print today's picks report")

    ev_p = sub.add_parser("ev", help="Calculate EV from model prob + odds")
    ev_p.add_argument("prob", type=float, help="Model win probability (0-1)")
    ev_p.add_argument("odds", type=int, help="American odds (e.g. -110, +115)")

    ats_p = sub.add_parser("ats", help="NBA ATS cover prob from game WP")
    ats_p.add_argument("wp", type=float, help="API game win probability (0-1)")
    ats_p.add_argument("spread", type=float, help="Spread (positive = fav by N)")
    ats_p.add_argument("--odds", type=int, default=-110, help="Juice (default -110)")

    args = ap.parse_args()
    if args.cmd == "report":
        cmd_report(args)
    elif args.cmd == "ev":
        cmd_ev(args)
    elif args.cmd == "ats":
        cmd_ats(args)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
