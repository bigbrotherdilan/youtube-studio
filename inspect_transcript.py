import json

data = json.load(open('ytb-edit-kit/videos/01_illusion_of_ai_developer/audio/words_tight.json', encoding='utf-8'))
for i, s in enumerate(data):
    print(f"[{s['start']:.1f}s]: {s['text']}")
