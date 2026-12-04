# News data for 3 December 2026. All facts checked 2026-12-04 against the
# pool file NEWS_POOL_1203.md. Event dates are honest: items whose event
# was 2 Dec are labelled 2 DEC, items that happened 3 Dec are 3 DEC.
# Tags: OFFICIAL = on the record, REPORTED = reported by 2+ outlets,
# CLAIM = one side's account, not independently verified.

DATE_LINE = "THURSDAY 3 DECEMBER 2026"
MASTHEAD = "THE WORLD IN ONE DAY"
SUBHEAD = "40 STORIES  -  9 REGIONS  -  THURSDAY 3 DECEMBER 2026"

HEADLINES = [
    {
        "n": 1, "region": "Europe", "tag": "OFFICIAL", "date": "3 DEC",
        "scene": "kyiv",
        "title": "KYIV HIT AGAIN AS NATO SPLITS",
        "title2": "ON SHOOTING DOWN MISSILES",
        "sub": "Mall in Obolon hit, police say 4 killed, 26 hurt, third straight day of strikes. Germany summons Russia's envoy.",
        "stat": "4 DEAD, 26 HURT",
    },
    {
        "n": 2, "region": "Middle East", "tag": "CLAIM", "date": "3 DEC",
        "scene": "hormuz",
        "title": "IRAN SAYS TANKER MINED IN",
        "title2": "HORMUZ AS OIL SLIDES",
        "sub": "IRGC says a tanker hit a mine. Brent falls $2.39 to $92.94, WTI $84.36. The mine claim is unverified.",
        "stat": "BRENT $92.94",
    },
    {
        "n": 3, "region": "North America", "tag": "OFFICIAL", "date": "3 DEC",
        "scene": "hearing",
        "title": "HUANG ADMITS NVIDIA CHIPS",
        "title2": "WERE SMUGGLED TO CHINA",
        "sub": "CEO testifies 3 hours in the Senate, admits chips reached China. Senators question his fitness to lead.",
        "stat": "3 HOURS TESTIMONY",
    },
]

SECONDARY = [
    {"n": 4, "region": "North America", "tag": "OFFICIAL", "date": "3 DEC",
     "scene": "signing",
     "title": "TRUMP SIGNS ENERGY BILL",
     "sub": "BAAJA is law. White House sees $1.5tn investment.",
     "stat": "$1.5TN FORECAST"},
    {"n": 5, "region": "South Asia", "tag": "OFFICIAL", "date": "3 DEC",
     "scene": "parliament",
     "title": "INDIA PASSES SEAT MAP BILL",
     "sub": "Rajya Sabha 177-65. Lok Sabha to 850, 33% women.",
     "stat": "177-65 VOTE"},
    {"n": 6, "region": "East Asia", "tag": "OFFICIAL", "date": "3 DEC",
     "scene": "train",
     "title": "KIM'S CHINA VISIT ENDS",
     "sub": "Kim ends a 3-day visit in Tianjin and heads home.",
     "stat": "3-DAY VISIT"},
    {"n": 7, "region": "North America", "tag": "REPORTED", "date": "3 DEC",
     "scene": "merger",
     "title": "TESLA-SPACEX MERGER TALKS",
     "sub": "Deal aimed by Christmas. Value put at $3.6tn.",
     "stat": "$3.6TN COMBINED"},
    {"n": 8, "region": "Global Markets", "tag": "REPORTED", "date": "3 DEC",
     "scene": "bitcoin",
     "title": "BITCOIN'S QUANTUM SCARE",
     "sub": "Bitcoin falls below $51,000 on US quantum warning.",
     "stat": "BELOW $51,000"},
    {"n": 9, "region": "Middle East", "tag": "OFFICIAL", "date": "3 DEC",
     "scene": "peacekeepers",
     "title": "GAZA FORCE: 500 IN 60 DAYS",
     "sub": "Up to 500 troops to deploy to Rafah within 60 days.",
     "stat": "500 TROOPS"},
    {"n": 10, "region": "South Asia", "tag": "OFFICIAL", "date": "3 DEC",
     "scene": "flood",
     "title": "NEPAL DECLARES 3,915 DEAD",
     "sub": "3,915 missing in August floods declared dead.",
     "stat": "3,915 DECLARED"},
    {"n": 11, "region": "Europe", "tag": "REPORTED", "date": "3 DEC",
     "scene": "missile",
     "title": "60 PATRIOTS STILL UNSIGNED",
     "sub": "60 Patriots still await the US defence secretary.",
     "stat": "60 MISSILES WAIT"},
    {"n": 12, "region": "SE Asia", "tag": "REPORTED", "date": "3 DEC",
     "scene": "currency",
     "title": "RUPIAH HITS RECORD LOW",
     "sub": "Rupiah closes at 18,433 to the dollar, a record low.",
     "stat": "18,433 PER $"},
    {"n": 13, "region": "North America", "tag": "OFFICIAL", "date": "3 DEC",
     "scene": "rocket",
     "title": "AMAZON ORDERS 120 LAUNCHES",
     "sub": "Amazon books 120 launches, 5,000+ satellites.",
     "stat": "120 LAUNCHES"},
    {"n": 14, "region": "SE Asia", "tag": "CLAIM", "date": "3 DEC",
     "scene": "mine",
     "title": "INDONESIA'S $200BN RARE EARTHS",
     "sub": "President claims a find worth over $200bn.",
     "stat": "$200BN CLAIM"},
    {"n": 15, "region": "Middle East", "tag": "REPORTED", "date": "3 DEC",
     "scene": "storm",
     "title": "GAZA STORM DROWNS BOY, 5",
     "sub": "Boy, 5, drowns in a second storm. 20,000 tents hit.",
     "stat": "20,000 TENTS"},
]

# One-line list items: (number, title, date, region, tag)
LIST_ITEMS = [
    (16, "Russia says it downed 918 drones overnight", "3 DEC", "Europe", "CLAIM"),
    (17, "Russia accuses UK and France over Kaliningrad plot", "3 DEC", "Europe", "CLAIM"),
    (18, "Bannu bomb kills 3 children and driver, 17 hurt", "2 DEC", "South Asia", "REPORTED"),
    (19, "Gunfire in Bitale, DR Congo", "3 DEC", "Africa", "REPORTED"),
    (20, "Sudan: Sen. Risch speaks out after Khartoum welcomed UAE exit", "3 DEC", "Africa", "REPORTED"),
    (21, "Migrant boat toll still unconfirmed: over 100 feared dead", "2 DEC", "Africa", "REPORTED"),
    (22, "US jobless claims 181,000, lowest since 1969", "3 DEC", "Global Markets", "OFFICIAL"),
    (23, "US services PMI 55.8 beats forecasts; jobs shrink", "3 DEC", "Global Markets", "OFFICIAL"),
    (24, "Dow -0.20% to 51,156.87, seven-win run ends", "3 DEC", "Global Markets", "REPORTED"),
    (25, "Nvidia -0.76% to $150.57; Tesla +0.04% to $424.76", "3 DEC", "Global Markets", "REPORTED"),
    (26, "Salesforce sinks 4.93% to $182.88 on weak outlook", "3 DEC", "Global Markets", "REPORTED"),
    (27, "YouTube TV rises to $89.99 a month, first rise in 2 years", "3 DEC", "North America", "OFFICIAL"),
    (28, "Trump pushes $1.5tn defence budget, no cuts allowed", "2 DEC", "North America", "OFFICIAL"),
    (29, "10-year Treasury stays above 5%; Dec hike odds 92%", "3 DEC", "Global Markets", "REPORTED"),
    (30, "Trump Accounts: only about 1 in 4 eligible children claim $1,000", "3 DEC", "North America", "REPORTED"),
    (31, "WMO: strongest El Nino on record runs into 2027", "3 DEC", "Global", "OFFICIAL"),
    (32, "UN climate body reforms after COP31 collapse", "3 DEC", "Global", "OFFICIAL"),
    (33, "SpiceJet grounds flights as cash runs out", "3 DEC", "South Asia", "REPORTED"),
    (34, "Hasina delays return home to before 31 Dec", "3 DEC", "South Asia", "REPORTED"),
    (35, "Malaysia SPM leak: 3 papers delayed, 400,000 pupils hit", "3 DEC", "SE Asia", "OFFICIAL"),
    (36, "KOSPI jumps 3.17% to 5,518.27, sixth straight gain", "3 DEC", "East Asia", "REPORTED"),
    (37, "Magnitude 5.0 quake off Balut Island, Philippines", "3 DEC", "SE Asia", "OFFICIAL"),
    (38, "California storm: $8-12bn loss est., 2 dead", "3 DEC", "North America", "OFFICIAL"),
    (39, "November averaged +2.05C, first month past 2C", "2 DEC", "Global", "OFFICIAL"),
    (40, "IDF replies to UN Lebanon war-crimes report", "3 DEC", "Middle East", "OFFICIAL"),
]

# Numbers bar: (value, label) - each maps to a story above
NUMBERS = [
    ("$92.94", "BRENT, 3 DEC CLOSE"),
    ("51,156.87", "DOW, -0.20%"),
    ("181,000", "JOBLESS CLAIMS"),
    ("+2.05C", "NOVEMBER HEAT"),
    ("918", "DRONES, RUSSIA CLAIM"),
    ("3,915", "NEPAL DECLARED DEAD"),
]

REGIONS = ["Europe", "Middle East", "North America", "East Asia",
           "South Asia", "SE Asia", "Africa", "Global", "Global Markets"]

TIMELINE = [
    ("06:30", "Kyiv mall hit"),
    ("09:16", "India vote"),
    ("15:00", "Huang"),
    ("20:06", "BAAJA signed"),
    ("21:00", "Close"),
]

DATE_CHECK_LEFT_OUT = [
    "Buffett dies (1 Dec) - not 3 Dec news",
    "Alaska quake 7.5 (29 Nov) - old",
    "Iran '7-day reopen Hormuz' (24 Sep) - old",
    "Venezuela vote 49-51 (6 Nov 2025) - old",
]
DATE_CHECK_NOT_YET = [
    "NFL result: Chiefs at Rams, after 01:15 UTC 4 Dec",
    "India delimitation: needs state votes, then president",
]

SOURCES = "Reuters - AP - BBC - CNN - Al Jazeera - Guardian - USGS - PHIVOLCS - WMO - US Treasury - IMF - Copernicus"
FOOTER = "Compiled after Thursday 3 December 2026 ended in UTC. Pictures drawn in code, not photos."
HOW_SURE = "OFFICIAL = on the record  -  REPORTED = 2+ outlets  -  CLAIM = one side's account"
