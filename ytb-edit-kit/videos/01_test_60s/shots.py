# 60-Second Humanized Test Cut
# Voice: Blended Kokoro (am_michael:0.6 + am_fenrir:0.4) with dramatic <break> cadence
# Audio: Voice + Dark Ambient Drone (-16dB) + Synchronized SFX
# Visuals: Bespoke visual plates (code_cascade, error_crash_2am, puzzle_shatter) + kinetic UI

GIFS = {}
REPOS = []
HUBLABEL = ""
FILES = {}

SHOTS = [
    dict(at="It feels like magic", kind="words", lines=[["IT FEELS LIKE", "MAGIC"]], gold={"MAGIC"}, size=210, sfx="click"),
    dict(at="You open a fresh browser", kind="chat", title="ChatGPT", lines=[
        ("you", "Build me a full SaaS dashboard with auth and payments", "sentence")
    ]),
    dict(at="and in eight seconds flat", kind="screen", src="screens/code_cascade.png", still=True, label="SaaS_Dashboard.tsx (400 lines)", sfx="whoosh"),
    dict(at="Your heart rate spikes", kind="gauge", label="DOPAMINE", accent_word="dopamine", at_word="dopamine", sfx="pop"),
    dict(at="I just built software", kind="words", lines=[["100X", "DEVELOPER"]], gold={"100X"}, size=230, sfx="hit"),
    dict(at="Until three days later", kind="words", lines=[["THREE DAYS", "LATER"]], gold={"THREE DAYS"}, size=200, sfx="scratch"),
    dict(at="You open the console", kind="screen", src="screens/error_crash_2am.png", still=True, label="Production Console (FATAL)", sfx="error"),
    dict(at="you paste it back to the AI", kind="chat", title="AI Debug Loop", lines=[
        ("you", "Fix this.", None),
        ("claude", "I apologize! Here is the corrected code...", "fix")
    ]),
    dict(at="and it breaks three other files", kind="chips", items=[
        ("3 FILES BROKEN", "red", "three"),
        ("UNEXPECTED CRASH", "red", "existed")
    ], sfx="error"),
    dict(at="And suddenly that intoxicating feeling", kind="meter", mode="vanish", label="CONFIDENCE", sfx="hit"),
    dict(at="Sitting in the dark", kind="words", lines=[["2:00 AM", "REALIZATION"]], gold={"2:00 AM"}, size=190),
    dict(at="You didn't build software", kind="strike2", old="I BUILT SOFTWARE", new="BROKEN CODE", strike_at="software", new_at="software", sfx="hit"),
    dict(at="You were handed a 12,000 piece", kind="screen", src="screens/puzzle_shatter.png", still=True, label="12,000 Disconnected Pieces", sfx="whoosh"),
]
