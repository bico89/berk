"""Win-probability model and pick engine."""

from .data import Pick, MAY18_PICKS
from .ev import (
    calculate_ev,
    calculate_confidence,
    implied_prob,
    wp_to_ats_prob,
)


def _mlb_model_prob(pick: Pick) -> float:
    """Factor-based MLB moneyline win-probability model.

    Base = market implied prob.
    Adjustments:
      sharp_adj   — each 10pp above 50% sharp adds ~1.5pp
      form_adj    — encoded in api_win_prob offset from implied
      net capped to [0.02, 0.98]

    api_win_prob for MLB bets carries the model's pre-computed game WP
    (rolled up from team form, pitching, home/away, rest, matchup).
    We apply a small sharp-money overlay on top.
    """
    base = implied_prob(pick.american_odds)
    sharp_adj = (pick.sharp_pct - 0.50) * 0.15
    # api_win_prob encodes form/situational signal; blend 70/30 with market
    form_signal = pick.api_win_prob - base
    model = base + sharp_adj + form_signal * 0.30
    return min(max(model, 0.02), 0.98)


def score_picks(picks: list[Pick]) -> list[Pick]:
    """Run all picks through the model and sort by EV descending."""
    for p in picks:
        if p.bet_type == "ATS":
            # NBA: normal-dist conversion of game WP → ATS cover prob
            p.model_prob = wp_to_ats_prob(p.api_win_prob, p.spread)
        else:
            # MLB: factor-based moneyline model
            p.model_prob = _mlb_model_prob(p)

        p.ev = calculate_ev(p.model_prob, p.american_odds)
        # Use api_win_prob (game-level) for confidence display, matching report
        p.confidence = calculate_confidence(p.api_win_prob, p.ev, p.sharp_pct)

    return sorted(picks, key=lambda x: x.ev, reverse=True)


def load_picks() -> list[Pick]:
    return score_picks(MAY18_PICKS)
