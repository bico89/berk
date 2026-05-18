"""Report formatter — matches EdgeFinder May 18 layout."""

from .data import Pick, FADES, SUNDAY_RESULTS


def _odds_str(odds: int) -> str:
    return f"+{odds}" if odds > 0 else str(odds)


def _pct(f: float) -> str:
    return f"{f * 100:.1f}%"


def _ev_str(ev: float) -> str:
    sign = "+" if ev >= 0 else ""
    return f"{sign}{ev * 100:.1f}% EV"


def _bar(label: str, width: int = 48) -> str:
    pad = max(0, width - len(label) - 2)
    return f"{'─' * ((width - len(label) - 2) // 2)} {label} {'─' * (pad - (width - len(label) - 2) // 2)}"


def render_pick_block(p: Pick) -> str:
    lines = []
    if p.headline_tag:
        lines.append(f"  [{p.headline_tag}]")
    lines.append(f"  {p.pick.upper():<30}  {_ev_str(p.ev):>12}")
    lines.append(f"  {p.time_str}  ·  {p.venue}")
    lines.append(f"  {_odds_str(p.american_odds)}  |  WP {_pct(p.api_win_prob)}  |  Model {_pct(p.model_prob)}")
    lines.append(f"  Sharp {_pct(p.sharp_pct)}  Public {_pct(p.public_pct)}  |  Confidence {_pct(p.confidence)}")
    if p.bullets:
        lines.append("  " + "  ·  ".join(p.bullets[:4]))
    return "\n".join(lines)


def render_report(picks: list[Pick]) -> str:
    nba = [p for p in picks if p.sport == "NBA"]
    mlb = [p for p in picks if p.sport == "MLB"]

    parts = []

    # Header
    parts.append("=" * 52)
    parts.append("  EdgeFinder · Mon May 18, 2026")
    parts.append("  WCF G1: OKC/SAS 8:30 PM  ·  ECF G1: NYK/CLE Tue")
    parts.append("  13 MLB games  ·  Real API data")
    parts.append("=" * 52)

    # Sunday results
    parts.append("")
    parts.append(_bar("SUNDAY RESULTS"))
    r = SUNDAY_RESULTS
    parts.append(f"  {r['record']}  — {' · '.join(r['wins'][:5])}")
    parts.append(f"  Misses: {' · '.join(r['losses'])}")
    for note in r["notable"]:
        parts.append(f"    • {note}")

    # NBA
    parts.append("")
    parts.append(_bar("NBA PICKS"))
    for p in nba:
        parts.append("")
        parts.append(render_pick_block(p))

    # MLB
    parts.append("")
    parts.append(_bar("MLB PICKS"))
    for p in mlb:
        parts.append("")
        parts.append(render_pick_block(p))

    # Fades
    parts.append("")
    parts.append(_bar("FADES"))
    for team, reason in FADES:
        parts.append(f"  ✗  {team:<20}  {reason}")

    # EV summary table
    parts.append("")
    parts.append(_bar("EV SUMMARY"))
    parts.append(f"  {'Pick':<28} {'Odds':>6} {'Model%':>8} {'EV%':>8} {'Conf':>6}")
    parts.append("  " + "─" * 58)
    for p in picks:
        parts.append(
            f"  {p.pick:<28} {_odds_str(p.american_odds):>6} "
            f"{_pct(p.model_prob):>8} {_ev_str(p.ev):>8} {_pct(p.confidence):>6}"
        )

    parts.append("")
    parts.append("=" * 52)
    return "\n".join(parts)
