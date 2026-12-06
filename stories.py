# stories.py — Sunday 6 December 2026 story set for the one-page broadsheet.
# FINAL EDITION refreshed 2026-12-06 22:00 WIB (15:00 GMT) before the
# 15:35Z cutoff, after R2 (rank 1,361/4,359, 49.95% for the 07:34Z page;
# standing entry is the 09:45Z mid-Sunday edition, commit 3b38145c).
# Changes vs mid-Sunday: F1 FORECAST -> result (Verstappen penultimate-lap
# pass on Piastri, Antonelli P3, polesitter Hadjar P8 — Autosport, The
# Race, Crash.net, RaceFans all agree); Hamas chief REPORTED -> CONFIRMED
# (Hamas official Bassem Naim confirmed Sbeih's death Sun; Reuters/medics
# 6 dead incl. 2 children); Gambia tally advanced to 64.15% reporting at
# 10:00 GMT (Barrow 49.90%, Darboe 27.94%, Gibba third 10.53%; IEC had
# declared 34/53 by 11:29 GMT per Dubawa, no winner declared); Fujian
# toll stands at 26 with Sunday hospital update (3 serious stabilising,
# 58 vehicles trapped — Xinhua Sun); Reko Diq Sunday minister figures
# (23 hostages, 19 freed, 9 dead incl. a soldier, 1,300+ evacuated —
# AP/CNN Sun); Bitcoin rebound $45,913 at 14:52 GMT +6.6% (Finnhub;
# PANews OKX $46,024 intraday); Hormuz Sunday probe detail (US intel saw
# no Iranian fire, intercepts show Iranian surprise — CNN; Iran asserts
# friendly fire and claims seized US drone boat); Bondi outcome detail
# (minute's silence, menorah lit, Albanese booed, pre-event arrest with
# fridge/car cleared safe — ABC/Guardian/News.com.au); chess Game 10
# under way from 14:00 GMT (15:00 CET Geneva, Gukesh White — FIDE/
# Chess.com), result after press time; Waltz press-secretary naming
# (Fri, WSJ/CNN) replaces the undated Congo brief. Neighbour study
# (ranks 1356/1358): ~7-8 stories only, giant single leads, Saturday
# stories led as Sunday news (Fort Hood execution, November US jobs) —
# our breadth (27 stories) and dating discipline are the edge; borrowed
# only the outcome-stat idea (Lap 57), figures verified on wires.
# Dating: stories belong to Sunday 6 Dec 2026 in some time zone, are still
# developing on Sunday, or are scheduled for Sunday (FORECAST). Older items
# are dated in-line and listed in DATE CHECK.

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
     "A semi-trailer's tyres ignited 600 m from the exit of Fujian's Jikeng "
     "tunnel late Friday, trapping 58 vehicles; 22 died at the scene, 4 in "
     "hospital. Three seriously hurt were stabilising Sunday; 5 detained "
     "— Xinhua/Reuters (Sat–Sun)",
     "tunnel"),
    ("AFRICA", "REPORTED",
     "Barrow closes on Gambia win",
     "With 64.15% reporting by 10:00 GMT Sunday, Barrow held 49.90% "
     "(164,694 votes) to Darboe's 27.94% in Saturday's marble vote. The "
     "IEC had declared 34 of 53 seats; no winner yet, final due Sunday "
     "night — Alkamba Times tally",
     "ballot"),
    ("MIDEAST", "CONFIRMED",
     "Hamas confirms chief killed",
     "An overnight Israeli strike on a Gaza City tower killed Nafez Sbeih, "
     "Hamas' fifth armed-wing chief; a Hamas official confirmed his death "
     "Sunday. Medics said six people died, including two children "
     "— Reuters (Sun)",
     "strike"),
]

MEDIUMS = [
    ("MIDEAST", "CONFIRMED", "Verstappen wins Abu Dhabi finale",
     "Penultimate-lap pass on Piastri seals fifth win of 2026; champion Antonelli third, polesitter Hadjar eighth — Autosport/The Race (Sun)", "f1"),
    ("OCEANIA", "CONFIRMED", "15,000 remember at Bondi",
     "Minute's silence and menorah lighting a year after the attack; Albanese booed, first responders applauded; arrest scare cleared — ABC (Sun)", "candles"),
    ("EUROPE", "REPORTED", "Ukraine hits missile-fuel plant",
     "Drones/missiles reportedly struck Redkino plant, Tver, overnight; 10 blasts reported — Kyiv Independent (Sun)", "plant"),
    ("ASIA", "CONFIRMED", "Reko Diq siege ends, mine halts",
     "Nine dead incl. a soldier; minister Sun: 23 hostages, 19 freed; 1,300+ evacuated; Barrick suspends all work, no restart date — AP/CNN (Sun)", "mine"),
    ("GLOBAL", "REPORTED", "Bitcoin rebounds toward $46,000",
     "$45,913 at 14:52 GMT Sun, up 6.6% on the day after Saturday's $40,833 low on quantum fears — Finnhub/PANews (Sun)", "coin"),
    ("MIDEAST", "CLAIMED", "Hormuz: F-16 probe, tankers ablaze",
     "US intel saw no Iranian fire; Iran asserts friendly fire, claims seized US drone boat; IRGC claims 5 tankers burned — CNN/WSJ (Sun)", "jet"),
    ("ASIA", "REPORTED", "MH370 search resumes Sunday",
     "Families say Ocean Infinity search restarted Sun, 12 years after the jet vanished with 239 aboard — Reuters (Sun)", "search"),
    ("MIDEAST", "CONFIRMED", "Lebanon's Aoun urges calm",
     "President calls Sun for de-escalation after days of Hezbollah protests injured soldiers — Reuters (Sun)", "flags"),
]

BRIEFS = [
    ("EUROPE", "CLAIMED", "Atesh partisans say they cut power to a Russian base in Crimea overnight (Sun) — Kyiv Independent"),
    ("ASIA", "CONFIRMED", "China coast guard expels Japanese fishing boat near Senkaku/Diaoyu, 2nd day running (Sun) — Xinhua/Reuters"),
    ("EUROPE", "REPORTED", "Meloni meets Le Pen in Rome Sunday as Europe's right eyes 2027 elections — Reuters"),
    ("ASIA", "REPORTED", "Bank of Japan told government it plans to raise rate to 1.5% next week (Sun) — Kyodo/Reuters"),
    ("OCEANIA", "CONFIRMED", "Meta says Australia teen social-media ban removed 1.5m accounts in first year (Sun) — Reuters"),
    ("OCEANIA", "CONFIRMED", "Niemann wins second Australian Open in playoff after Hisatsune's course-record 63 (Sun) — Reuters"),
    ("OCEANIA", "CONFIRMED", "Surfer in his 20s killed in shark attack off Narooma, New South Wales (Sun) — police via Reuters"),
    ("EUROPE", "REPORTED", "CIA chief Ratcliffe: Putin unlikely to weigh a Ukraine peace deal before spring (Sun) — Guardian"),
    ("AMERICAS", "CONFIRMED", "US executes Fort Hood shooter Nidal Hasan by firing squad, first since 1961 (Sat) — AP/Reuters eyewitness"),
    ("EUROPE", "REPORTED", "Russian attacks kill at least 12 in Ukraine; Kaniv Dnipro dam targeted (Sat) — Reuters"),
    ("EUROPE", "REPORTED", "MI6 chief: over 600,000 Russian troops killed in Ukraine (Sat) — CNN/AP"),
    ("MIDEAST", "REPORTED", "Saudi coalition launches 'decisive response' after Houthi missile toward Riyadh (Sat) — Reuters"),
    ("ASIA", "CONFIRMED", "Nvidia delays 10-Q, flags material weaknesses in controls (Sat) — CNBC"),
    ("AMERICAS", "CONFIRMED", "Trump invites Nigeria's Tinubu and Kenya's Ruto to Miami G20 Dec 14–15 — ThisDay/Bloomberg"),
    ("GLOBAL", "REPORTED", "Chess: Sindarov leads Gukesh 5.5–3.5; Game 10 under way in Geneva Sun 14:00 GMT — FIDE"),
    ("AMERICAS", "CONFIRMED", "Trump names UN envoy Mike Waltz White House press secretary from Jan 1 (Fri) — WSJ/CNN"),
]

STATS = [
    ("26", "dead in Fujian tunnel fire"),
    ("49.9%", "Barrow, 64.2% of Gambia in"),
    ("15,000", "at Bondi 'We Are One' vigil"),
    ("1,300+", "evacuated at Reko Diq mine"),
    ("$45,913", "Bitcoin Sun 14:52 GMT"),
    ("Lap 57", "Verstappen's winning pass"),
]

TIMELINE = [
    ("08:00", "Bondi 'We Are One' vigil began (GMT)"),
    ("10:00", "Gambia tally: Barrow 49.9%, 64.15% in"),
    ("13:00", "Abu Dhabi GP lights out (GMT)"),
    ("14:00", "Chess Game 10 under way, Geneva (GMT)"),
    ("14:37", "Verstappen wins Abu Dhabi finale"),
    ("Night", "Gambia final result due (IEC)"),
]

DATE_CHECK = [
    "Wires cut-off 22:00 WIB Sun (15:00 GMT Sun); final edition — F1 result in, Gambia count still open.",
    "Dated carry-overs: Fujian fire (Fri 23:50 local, toll Sat, injured Sun); Gambia vote (Sat, tally Sun);",
    "F1 qualifying (Sat, race Sun); F-16 loss (Fri, probe Sat–Sun); Reko Diq (Fri–Sat, ended Sun); Waltz (Fri).",
    "Russian strikes, MI6 speech, Saudi–Houthi strikes, Hasan execution (all Sat); Nvidia (Fri).",
    "Excluded as older: MH370 disappearance (2014, search Sun), Bondi attack (Dec 14, 2025; 16th victim Nov 2026), Fort Hood (2009).",
    "NOT YET HAPPENED at cut-off: Gambia final declaration (due Sun night), chess Game 10 result (in progress).",
]
