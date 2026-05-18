"""Game data structures and sample data for May 18, 2026 report."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Pick:
    sport: str           # "NBA" | "MLB"
    bet_type: str        # "ATS" | "ML"
    game: str
    pick: str
    american_odds: int
    time_str: str
    venue: str

    # Model inputs
    api_win_prob: float          # game win prob from API
    sharp_pct: float             # fraction of sharp money on pick side
    public_pct: float            # fraction of public money on pick side
    spread: Optional[float] = None  # ATS spread (positive = pick team favored by N)

    # Computed (filled by engine)
    model_prob: float = 0.0
    ev: float = 0.0
    confidence: float = 0.0

    # Narrative bullet points
    bullets: list[str] = field(default_factory=list)
    headline_tag: str = ""


# May 18, 2026 — sourced from report
MAY18_PICKS: list[Pick] = [
    Pick(
        sport="NBA", bet_type="ATS",
        game="SAS Spurs @ OKC Thunder",
        pick="OKC Thunder -8.5",
        american_odds=-110,
        time_str="8:30 PM ET",
        venue="Paycom Center",
        api_win_prob=0.691,
        sharp_pct=0.71,
        public_pct=0.29,
        spread=8.5,
        bullets=[
            "Sharp 71% RLM",
            "OKC 69.1% WP — API",
            "OKC 8-0 in playoffs",
            "SAS first WCF game",
        ],
        headline_tag="WCF G1 TONIGHT",
    ),
    Pick(
        sport="NBA", bet_type="ATS",
        game="CLE Cavaliers @ NYK Knicks",
        pick="NYK Knicks -9",
        american_odds=-110,
        time_str="Tue May 19 · 8:00 PM ET",
        venue="MSG",
        api_win_prob=0.705,
        sharp_pct=0.68,
        public_pct=0.32,
        spread=9.0,
        bullets=[
            "NYK 70.5% WP — API",
            "NYK 8+ days rest",
            "CLE played G7 last night",
            "MSG home court",
        ],
        headline_tag="ECF G1 TOMORROW",
    ),
    Pick(
        sport="MLB", bet_type="ML",
        game="ATL Braves @ MIA Marlins",
        pick="ATL Braves ML",
        american_odds=-165,
        time_str="6:40 PM ET",
        venue="loanDepot Park",
        api_win_prob=0.653,
        sharp_pct=0.68,
        public_pct=0.32,
        bullets=[
            "Sharp 68%",
            "ATL swept BOS 3-0",
            "MIA 1-9 last 10 road",
            "ATL hottest NL team",
        ],
        headline_tag="TOP MLB PICK",
    ),
    Pick(
        sport="MLB", bet_type="ML",
        game="NYM Mets @ WSH Nationals",
        pick="NYM Mets ML",
        american_odds=-150,
        time_str="6:45 PM ET",
        venue="Nationals Park",
        api_win_prob=0.626,
        sharp_pct=0.65,
        public_pct=0.35,
        bullets=[
            "NYM won Subway Series 2-1",
            "Walk-off win yesterday",
            "WSH 12-18 home",
            "NYM top-5 NL offense",
        ],
    ),
    Pick(
        sport="MLB", bet_type="ML",
        game="LAD Dodgers @ SD Padres",
        pick="LAD Dodgers ML",
        american_odds=-145,
        time_str="9:40 PM ET",
        venue="Petco Park",
        api_win_prob=0.616,
        sharp_pct=0.65,
        public_pct=0.35,
        bullets=[
            "LAD swept LAA 31-3 in 3G",
            "LAD 31-16 best NL record",
            "Petco Park suppresses offense",
            "SD won yesterday 8-3",
        ],
    ),
    Pick(
        sport="MLB", bet_type="ML",
        game="BOS Red Sox @ KC Royals",
        pick="KC Royals ML",
        american_odds=115,
        time_str="7:10 PM ET",
        venue="Kauffman Stadium",
        api_win_prob=0.482,
        sharp_pct=0.60,
        public_pct=0.40,
        bullets=[
            "KC 28-18 record",
            "KC swept STL 2-0",
            "BOS swept by ATL 3-0",
            "+115 plus-money value",
        ],
    ),
    Pick(
        sport="MLB", bet_type="ML",
        game="AZ Diamondbacks @ SF Giants",
        pick="SF Giants ML",
        american_odds=-130,
        time_str="9:40 PM ET",
        venue="Oracle Park",
        api_win_prob=0.584,
        sharp_pct=0.62,
        public_pct=0.38,
        bullets=[
            "SF 15-7 Oracle Park",
            "SF swept ATH 2-0",
            "AZ coming from Coors altitude",
        ],
    ),
]


FADES = [
    ("HOU Astros", "Cold offense — shut out 8-0 by TEX"),
    ("NYY Yankees", "Lost Subway Series 2-1 including walk-off"),
    ("MIA Marlins", "1-9 last 10 road — facing ATL elite lineup"),
]


SUNDAY_RESULTS = {
    "record": "9-2",
    "wins": ["TB", "ATL", "PHI", "NYM", "LAD", "SF", "SD", "BAL", "CLE (G7)"],
    "losses": ["DET Pistons (CLE won G7 by 31)", "HOU (shut out 8-0 by TEX)"],
    "notable": [
        "CLE 125, DET 94 — CLE wins G7, advances to ECF",
        "NYM 7, NYY 6 — walk-off Subway Series",
        "KC 2, STL 0 — shutout",
        "LAD 10, LAA 1",
    ],
}
