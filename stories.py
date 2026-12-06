# stories.py — Sunday 6 December 2026 story set for the one-page broadsheet.
# Refreshed 2026-12-06 14:45 WIB (07:45 GMT) pre-R2 re-sweep: Gambia tally
# advanced to 03:00 GMT (Barrow 49.0%, 18.87% reporting); Bitcoin crash,
# Atesh Crimea claim, Ratcliffe spring warning and the NSW shark death
# added from Sunday wires. Every figure
# below was read from a named wire; contested figures follow the primary
# wire and carry their source inline. Dating: stories belong to Sunday
# 6 Dec 2026 in some time zone, are still developing on Sunday, or are
# scheduled for Sunday (FORECAST). Older items are dated in-line and
# listed in DATE CHECK.

REGIONS = {
    "ASIA":    (196, 60, 44),
    "MIDEAST": (214, 132, 30),
    "AFRICA":  (52, 140, 84),
    "EUROPE":  (52, 96, 168),
    "AMERICAS":(120, 70, 160),
    "OCEANIA": (30, 150, 160),
    "GLOBAL":  (90, 90, 90),
}

# (region, certainty, headline, dek-with-outlet, scene-key)
HEROES = [
    ("ASIA", "CONFIRMED",
     "Tunnel fire toll reaches 26",
     "A semi-trailer's tyres ignited 600 m from the exit of Fujian's 2.4 km "
     "Jikeng tunnel late Friday. 22 died at the scene, 4 in hospital, 10 "
     "hurt (2 critical); 5 detained. Beijing orders nationwide bus and "
     "tunnel safety checks — Xinhua/CCTV via Reuters (Sat)",
     "tunnel"),
    ("AFRICA", "REPORTED",
     "Barrow stretches Gambia lead",
     "With 18.87% reporting at 03:00 GMT Sunday, President Adama Barrow "
     "held 49.0% (35,252 votes) to Ousainou Darboe's 29.8% and Talib "
     "Bensouda's 15.1% in Saturday's marble vote. The electoral "
     "commission announces the final result Sunday night — Alkamba "
     "Times tally / Reuters",
     "ballot"),
    ("MIDEAST", "FORECAST",
     "Hadjar on pole for F1 finale",
     "Isack Hadjar took a maiden pole (1:23.956) ahead of champion Kimi "
     "Antonelli and George Russell; Max Verstappen starts fourth. The "
     "58-lap Abu Dhabi season finale at Yas Marina starts 13:00 GMT "
     "Sunday — Formula1.com / FIA (Sat qualifying)",
     "f1"),
]

MEDIUMS = [
    ("MIDEAST", "REPORTED", "US probes F-16 loss as possible friendly fire",
     "Probe leans to a missile from another US jet over Hormuz on Friday; "
     "pilot stable after drone-boat rescue — CNN (Sat)", "jet"),
    ("MIDEAST", "CONFIRMED", "Hezbollah vows protest campaign",
     "Naim Qassem pledges civil action against Lebanon's government after a "
     "week of Beirut protests; army arrested 13 over grenades — Reuters (Sat)", "flags"),
    ("OCEANIA", "FORECAST", "Bondi remembers at dusk",
     "15,000 expected at Sunday's 19:00 AEDT 'We Are One' concert, a year "
     "after the Dec 14 attack killed 15 — Reuters (Sun)", "candles"),
    ("GLOBAL", "REPORTED", "Bitcoin steadies after $42k break",
     "Fell to $41,666 late Friday, first below $42,000 since Jan 2024, "
     "on AI-encryption fears; $3.79bn liquidated — Bloomberg / "
     "CoinDesk (Fri–Sun)", "coin"),
    ("AMERICAS", "CONFIRMED", "Trump invites Tinubu, Ruto to Miami G20",
     "Nigeria's and Kenya's presidents join the Dec 14–15 summit as guests; "
     "IMF and World Bank heads not invited — ThisDay / Bloomberg", "globe"),
    ("ASIA", "CONFIRMED", "Nvidia delays 10-Q, flags weak controls",
     "Chip giant discloses material weaknesses; investors question Huang's "
     "testimony against its accounting — CNBC (Sat)", "chip"),
    ("ASIA", "CONFIRMED", "Eight killed in Reko Diq mine attack",
     "An Australian, two South Africans and five Pakistanis killed; about "
     "30 held hostage, 950+ secured — CNN (Sat)", "mine"),
    ("GLOBAL", "CONFIRMED", "UN: strongest El Niño on record",
     "Forecast to peak and persist into 2027 — UN via Times News Now", "wave"),
]

BRIEFS = [
    ("ASIA", "CONFIRMED", "Modi addresses police chiefs in Tirupati (Sun) — Daily Jagran"),
    ("EUROPE", "CLAIMED", "Atesh partisans say they cut power to a Russian base in Crimea overnight (Sun) — Kyiv Independent"),
    ("GLOBAL", "FORECAST", "Chess: Sindarov leads Gukesh 5.5–3.5; Game 10 Geneva Sun 14:00 GMT — FIDE"),
    ("AMERICAS", "CONFIRMED", "US executes Fort Hood shooter Nidal Hasan by firing squad, first since 1961 (Sat) — AP/CNN"),
    ("EUROPE", "REPORTED", "CIA chief Ratcliffe: Putin unlikely to weigh a Ukraine peace deal before spring (Sun) — Guardian"),
    ("AFRICA", "FORECAST", "Beach Soccer AFCON final: Senegal v Morocco, Saly (Sun) — CAF"),
    ("MIDEAST", "CLAIMED", "Iran's IRGC says it seized the US drone boat that rescued the F-16 pilot — ISW (Sat)"),
    ("MIDEAST", "REPORTED", "Oil tanker catches fire off Fujairah; crew injured — Middle East Eye"),
    ("EUROPE", "REPORTED", "Russian attacks kill at least 12 in Ukraine; Kaniv Dnipro dam targeted (Sat) — Reuters"),
    ("EUROPE", "REPORTED", "MI6 chief: over 600,000 Russian troops killed in Ukraine (Sat) — CNN/AP"),
    ("AMERICAS", "CONFIRMED", "UN Ambassador Mike Waltz to be Trump's press secretary from 1 Jan 2027 — wire reports"),
    ("AMERICAS", "CONFIRMED", "Edmundo González returns to Venezuela after 2+ years in exile — Times News Now"),
    ("AMERICAS", "FORECAST", "Fed meets Dec 9; futures price 91.3% chance of a 25 bp hike — Reuters"),
    ("MIDEAST", "REPORTED", "Saudi coalition launches 'decisive response' after Houthi missile toward Riyadh (Sat) — Reuters"),
    ("OCEANIA", "CONFIRMED", "Surfer killed in shark attack in New South Wales (Sun) — police via AP"),
    ("AFRICA", "REPORTED", "Congo rebel fighting rages on toward Uvira a year after peace deal — AP"),
]

STATS = [
    ("26", "dead in Fujian tunnel fire"),
    ("49.0%", "Barrow, 18.9% of Gambia in"),
    ("1:23.956", "Hadjar's maiden F1 pole lap"),
    ("12", "killed by Russian attacks Sat"),
    ("8", "killed in Reko Diq mine attack"),
    ("$41,666", "Bitcoin Fri low, first since Jan 2024"),
]

TIMELINE = [
    ("03:00", "Gambia tally: Barrow 49.0% (GMT)"),
    ("08:00", "Bondi 'We Are One' concert (19:00 AEDT)"),
    ("13:00", "Abu Dhabi GP lights out (GMT)"),
    ("14:00", "Chess Game 10, Geneva (GMT)"),
    ("15:35", "Final deadline for this page (GMT)"),
    ("Night", "Gambia final result due (IEC)"),
]

DATE_CHECK = [
    "Wires cut-off 14:45 WIB Sun (07:45 GMT Sun); Sunday still developing — later editions follow.",
    "Dated carry-overs: Fujian fire (Fri 23:50 local, toll Sat); Gambia vote (Sat, tally Sun);",
    "F1 qualifying (Sat, race Sun); F-16 loss (Fri, probe Sat); Reko Diq (Fri–Sat); Bitcoin (Fri).",
    "Russian strikes, MI6 speech, Saudi–Houthi strikes, Hasan execution (all Sat); Nvidia (Fri).",
    "Excluded as older: Spain election (Nov 30), Kim–Xi talks (Dec 2), Kyiv strike (Dec 2),",
    "Buffett obituary (Dec 3), Bondi attack (Dec 14, 2025), Fort Hood shooting (2009).",
    "NOT YET HAPPENED at cut-off: F1 race, Gambia final, Bondi concert, chess G10 — FORECAST.",
]
