import re

with open("video.md", "r", encoding="utf-8") as f:
    text = f.read()

# Spoken blocks are the text after Voiceover or in quotes
spoken_paragraphs = []
in_act = False

for line in text.splitlines():
    line = line.strip()
    if line.startswith("## ACT"):
        in_act = True
        continue
    if not in_act:
        continue
    # Skip any markdown cues, headers, rules, timestamps
    if not line or line.startswith("#") or line.startswith("---") or line.startswith("*"):
        continue
    if line.startswith("`[") or line.startswith("["):
        continue
    
    # Clean out speaker prefixes like **Voiceover (Intimate):**
    cleaned = re.sub(r'^\*\*[A-Za-z0-9_ ()-]+\*\*[: ]*', '', line)
    # Strip any inline bracketed cues like `[SFX: ...]`
    cleaned = re.sub(r'`?\[[A-Za-z0-9\-_ :.,/\#]+\]`?', '', cleaned).strip()
    # Strip quotes and italics formatting
    cleaned = cleaned.replace('*', '').strip('"').strip("'")
    
    if cleaned and not cleaned.startswith("Path Number") and not cleaned.startswith("Act "):
        spoken_paragraphs.append(cleaned)

clean_spoken = "\n\n".join(spoken_paragraphs)
with open("ytb-edit-kit/videos/01_illusion_of_ai_developer/audio/voiceover_clean.txt", "w", encoding="utf-8") as f:
    f.write(clean_spoken)

print(f"Extracted clean voiceover: {len(clean_spoken.split())} words")
print("First 200 chars:")
print(clean_spoken[:200])
