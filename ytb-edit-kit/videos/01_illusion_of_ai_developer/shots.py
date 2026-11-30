# Shot plan for Video 1: The Illusion of the AI Developer (Why 99% Will Fail)
# Brand: Obsidian Black (#0B0D11) + Crisp White (#F8F9FA) + Electric Amber (#FFB800) + Crimson (#FF3B30)
# Fonts: Syne Bold + Plus Jakarta Sans + Space Mono

GIFS = {}
REPOS = [
    ("01", "STATE", "Where truth lives"),
    ("02", "DATA FLOW", "How info moves"),
    ("03", "FAILURE MODES", "When things break")
]
HUBLABEL = "architecture"
FILES = {
    "system_spec": ("system_architecture.yaml", [
        "service: ai_orchestration",
        "state_store: postgres_cloud",
        "api_layer: cloud_edge_functions",
        "failure_recovery: exponential_backoff"
    ])
}

SHOTS = [
    # --- ACT 1: THE EUPHORIC LIE ---
    dict(at="It feels like magic", kind="words", lines=[["IT FEELS LIKE", "MAGIC"]], gold={"MAGIC"}, size=210, sfx="click"),
    dict(at="You open a fresh browser", kind="chat", title="ChatGPT", lines=[
        ("you", "Build me a full SaaS dashboard with auth and payments", "sentence")
    ]),
    dict(at="spits out 400 lines", kind="words", lines=[["100X", "DEVELOPER"]], gold={"100X"}, size=230, sfx="hit"),
    dict(at="A rush of pure dopamine", kind="gauge", label="DOPAMINE", accent_word="dopamine", at_word="dopamine", sfx="pop"),
    dict(at="until three days later", kind="words", lines=[["THREE DAYS", "LATER"]], gold={"THREE DAYS"}, size=200, sfx="scratch"),
    dict(at="You open the console", kind="term", title="Production Console", lines=[
        ("cmd", "npm run start", None),
        ("err", "Unhandled Exception: Invariant Violation", "errors"),
        ("err", "FATAL: Cannot read properties of undefined", "pronounce")
    ], sfx="whoosh"),
    dict(at="you paste it back to the AI", kind="chat", title="AI Debug Loop", lines=[
        ("you", "Fix this error.", None),
        ("claude", "I apologize! Here is the corrected code...", "fix")
    ]),
    dict(at="And it breaks three other files", kind="chips", items=[
        ("3 FILES BROKEN", "red", "three"),
        ("SCHEMA REWRITTEN", "red", "schema"),
        ("DEPRECATED LIB", "red", "deprecated")
    ], sfx="error"),
    dict(at="And suddenly, that intoxicating feeling", kind="meter", mode="vanish", label="CONFIDENCE", sfx="hit"),
    dict(at="Because sitting in the dark at 2", kind="words", lines=[["2:00 AM", "REALIZATION"]], gold={"2:00 AM"}, size=190),
    dict(at="You didn't build software", kind="strike2", old="I BUILT SOFTWARE", new="12,000 PIECE PUZZLE", strike_at="software", new_at="puzzle", sfx="hit"),

    # --- ACT 2: THE PARADOX ---
    dict(at="Every tech CEO on Wall Street", kind="strike2", old="SYNTAX MATTERS", new="SYSTEM DESIGN WINS", strike_at="fairytale", new_at="pill", sfx="whoosh"),
    dict(at="The number of people who think", kind="bars2", title="Software Reality Divergence", a=("Code Generators", 95), b=("Engineers Who Understand", 5), b_at="magnitude", sfx="hit"),
    dict(at="It looks like a golden age", kind="chips", items=[
        ("GOLDEN AGE", "gold", "golden"),
        ("DEMOCRATIZATION", "gold", "democratization")
    ]),
    dict(at="Until you look at the other curve", kind="words", lines=[["THE OTHER", "CURVE"]], gold={"CURVE"}, size=210, sfx="scratch"),
    dict(at="While code generation is reaching", kind="nodes", items=[
        ("Memory?", 960, 190, "memory"),
        ("Network?", 1480, 830, "network"),
        ("Database?", 440, 830, "database")
    ], sfx="whoosh"),
    dict(at="The tech industry has a term", kind="words", lines=[["AI SLOP", "SOFTWARE"]], gold={"AI SLOP"}, size=220, sfx="hit"),
    dict(at="It looks good in a 30-second", kind="chips", items=[
        ("30s DEMO", "gold", "demo"),
        ("10K LIKES", "gold", "likes"),
        ("BUCKLES & DIES", "red", "dies")
    ]),
    dict(at="Here is the uncomfortable reality", kind="strike2", old="OBSOLETE ENGINEERS", new="OBSOLETE SYNTAX", strike_at="reality", new_at="syntax", sfx="whoosh"),

    # --- ACT 3: THE ANATOMY OF REAL SOFTWARE ---
    dict(at="Think about it like this", kind="words", lines=[["50-STORY", "SKYSCRAPER"]], gold={"SKYSCRAPER"}, size=200),
    dict(at="The beginner looks at the mountain", kind="strike2", old="A BUILDING", new="A PILE OF DEBRIS", strike_at="building", new_at="debris", sfx="hit"),
    dict(at="A software engineer is not a bricklayer", kind="pick2", left=("BRICKLAYER", "Generates raw syntax", "bricklayer"), right=("ARCHITECT", "Designs the system", "architect"), sfx="whoosh"),
    dict(at="When you understand system design", kind="flow", items=[
        ("map", "System Design", "system"),
        ("claude", "AI Bricklayer", "bricklayer"),
        ("check", "Real Software", "works")
    ]),
    dict(at="Every piece of software on Earth", kind="hub", mode="intro", sfx="whoosh"),
    dict(at="Where does the truth live", kind="chapter", no="01", name="STATE & PERSISTENCE", sub="Where truth lives", sfx="click"),
    dict(at="How does information travel", kind="chapter", no="02", name="DATA FLOW", sub="Under 200ms across the globe", sfx="click"),
    dict(at="Amateurs design for when everything goes right", kind="chapter", no="03", name="FAILURE MODES", sub="When things break", sfx="click"),
    dict(at="When you look at software through these three lenses", kind="file", file="system_spec", marks=[(0, "lenses"), (2, "instructions")]),

    # --- ACT 4: THE HARDWARE MYTH ---
    dict(at="This brings me to the second biggest lie", kind="words", lines=[["LIE #2:", "HARDWARE"]], gold={"HARDWARE"}, size=210, sfx="hit"),
    dict(at="That is pure marketing garbage", kind="strike2", old="$3,000 CUSTOM GPU RIG", new="$0 CLOUD TERMINAL", strike_at="garbage", new_at="cloud", sfx="hit"),
    dict(at="When top engineering teams build", kind="flow", items=[
        ("terminal", "Lightweight Laptop", "laptops"),
        ("cube", "Cloud APIs", "APIs"),
        ("check", "Test State", "state")
    ], sfx="whoosh"),
    dict(at="You do not need an expensive GPU", kind="words", lines=[["HARDWARE IS NOT", "LEVERAGE"]], gold={"LEVERAGE"}, size=200),
    dict(at="If you have a potato laptop", kind="chips", items=[
        ("POTATO LAPTOP", "gold", "laptop"),
        ("CHROMEBOOK", "gold", "Chromebook"),
        ("10,000 USERS", "green", "10,000")
    ]),

    # --- ACT 5: THE CHOICE ---
    dict(at="So right now, if you are sitting", kind="words", lines=[["TWO PATHS", "AHEAD"]], gold={"TWO PATHS"}, size=210),
    dict(at="You can stay a prompt hobbyist", kind="pick2", left=("PROMPT HOBBYIST", "Resets to zero", "hobbyist"), right=("TRUE BUILDER", "Master of Systems", "builder")),
    dict(at="Or path number two", kind="nodes", items=[
        ("System Design", 960, 190, "system"),
        ("Data Flow", 1480, 830, "data"),
        ("State Architecture", 440, 830, "state")
    ], sfx="whoosh"),
    dict(at="If you choose path number two", kind="words", lines=[["WELCOME", "HOME"]], gold={"HOME"}, size=220, sfx="ding"),
    dict(at="In the very next video", kind="flow", items=[
        ("browser", "Blank Page", "blank"),
        ("cube", "Build AI App", "software"),
        ("check", "$0 Hardware", "hardware")
    ]),
    dict(at="Click right here and let's start building", kind="words", lines=[["NEXT:", "WE BUILD"]], gold={"BUILD"}, size=240, sfx="hit")
]
