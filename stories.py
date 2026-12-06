# stories.py — Sunday 6 December 2026 story set for the one-page broadsheet.
# MID-SUNDAY EDITION refreshed 2026-12-06 16:45 WIB (09:45 GMT) after R2
# (rank 1,361/4,359, 49.95%): Bondi 'We Are One' concert moved FORECAST ->
# happened (15,000 crowd, Albanese speech, 08:00 GMT start); Gambia tally
# advanced to 49.06% reporting (Barrow 54.41%); Reko Diq resolved (all 7
# attackers killed, 1,000+ evacuated, Barrick suspends operations Sunday);
# Bitcoin Sunday level ~$44,308 at 09:40 GMT; new Sunday stories added:
# Israel says Hamas armed-wing chief Nafez Sbeih killed overnight (Reuters,
# Hamas not confirmed), Ukraine Redkino chemical-plant strike reported
# overnight (Kyiv Independent/Ukrinform), MH370 search resumes Sunday
# (Reuters), Lebanon's Aoun urges de-escalation Sunday (Reuters), Senkaku
# expulsion, Meloni-Le Pen Rome meeting, BOJ 1.5% plan, Meta teen-ban
# figures, Niemann Australian Open win. Fujian toll unchanged at 26
# (Xinhua/Reuters). Every figure below was read from a named wire;
# contested figures follow the primary wire and carry their source inline.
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
     "tunnel late Friday. 22 died at the scene, 4 in hospital, 10 hurt; 5 "
     "detained. Beijing orders nationwide safety checks — Xinhua via "
     "Reuters (Sat)",
     "tunnel"),
    ("AFRICA", "REPORTED",
     "Barrow pulls clear in Gambia",
     "With 49.06% reporting Sunday morning, President Adama Barrow held "
     "54.41% (128,899 votes) to Darboe's 28.82% and Bensouda's 10.10% in "
     "Saturday's marble vote. Final result due Sunday night — Alkamba "
     "Times tally / Reuters",
     "ballot"),
    ("MIDEAST", "REPORTED",
     "Israel says Hamas chief killed",
     "Israel said Sunday it killed Nafez Sbeih, head of Hamas' military "
     "wing, in an overnight strike on Gaza; Netanyahu vowed to 'settle "
     "accounts' with Hamas leaders. Hamas has not confirmed the death — "
     "Reuters (Sun)",
     "strike"),
]

MEDIUMS = [
    ("MIDEAST", "FORECAST", "Hadjar on pole for F1 finale",
     "Maiden pole 1:23.956; 58-lap Abu Dhabi finale starts 13:00 GMT Sun — Formula1.com (Sat quali)", "f1"),
    ("OCEANIA", "CONFIRMED", "15,000 remember at Bondi",
     "'We Are One' concert began 08:00 GMT; Albanese addressed the crowd a year after the attack — Sky/Reuters (Sun)", "candles"),
    ("EUROPE", "REPORTED", "Ukraine hits missile-fuel plant",
     "Drones/missiles reportedly struck Redkino plant, Tver, overnight; 10 blasts reported — Kyiv Independent (Sun)", "plant"),
    ("ASIA", "CONFIRMED", "Reko Diq siege ends, mine halts",
     "All 7 attackers killed, 1,000+ evacuated; Barrick suspends work Sun after 8 hostages died — AP/CNN (Sun)", "mine"),
    ("GLOBAL", "REPORTED", "Bitcoin steadies near $44,300",
     "$44,308 at 09:40 GMT Sun after Sat low $40,833; down ~27% in a week on quantum fears — Finnhub/CoinGecko (Sun)", "coin"),
    ("MIDEAST", "CLAIMED", "Hormuz: F-16 probe, tankers ablaze",
     "US probes possible friendly fire Fri; IRGC claims 5 tankers burned, UKMTO logs 3 incidents — CNN (Sat–Sun)", "jet"),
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
    ("GLOBAL", "FORECAST", "Chess: Sindarov leads Gukesh 5.5–3.5; Game 10 Geneva Sun 14:00 GMT — FIDE"),
    ("AFRICA", "REPORTED", "Congo rebel fighting rages on toward Uvira a year after peace deal — AP"),
]

STATS = [
    ("26", "dead in Fujian tunnel fire"),
    ("54.4%", "Barrow, 49.1% of Gambia in"),
    ("15,000", "at Bondi 'We Are One' concert"),
    ("1,000+", "evacuated at Reko Diq mine"),
    ("$44,308", "Bitcoin Sun 09:40 GMT"),
    ("10", "blasts reported at Redkino plant"),
]

TIMELINE = [
    ("AM", "Gambia tally: Barrow 54.4%, 49.06% in"),
    ("08:00", "Bondi 'We Are One' concert began (GMT)"),
    ("09:45", "Wires cut-off for this edition (GMT)"),
    ("13:00", "Abu Dhabi GP lights out (GMT)"),
    ("14:00", "Chess Game 10, Geneva (GMT)"),
    ("Night", "Gambia final result due (IEC)"),
]

DATE_CHECK = [
    "Wires cut-off 16:45 WIB Sun (09:45 GMT Sun); Sunday still developing — F1 edition follows.",
    "Dated carry-overs: Fujian fire (Fri 23:50 local, toll Sat); Gambia vote (Sat, tally Sun);",
    "F1 qualifying (Sat, race Sun); F-16 loss (Fri, probe Sat–Sun); Reko Diq (Fri–Sat, ended Sun).",
    "Russian strikes, MI6 speech, Saudi–Houthi strikes, Hasan execution (all Sat); Nvidia (Fri).",
    "Excluded as older: MH370 disappearance (2014, search Sun), Bondi attack (Dec 14, 2025; 16th victim Nov 2026), Fort Hood (2009).",
    "NOT YET HAPPENED at cut-off: F1 race, Gambia final, chess G10 — marked FORECAST.",
]
