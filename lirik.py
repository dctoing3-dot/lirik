import time
import os

def clear_screen():
    os.system("clear")

def type_text(text, speed=0.045):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(speed)
    print()

def wait_until(start_time, target_time):
    now = time.time() - start_time
    if target_time > now:
        time.sleep(target_time - now)

def section_header(text):
    print(f"\n  ✦ {text} ✦")
    print("  " + "─" * 30)

clear_screen()
print("╔" + "═" * 43 + "╗")
print("║  🎵 Shape of My Heart - Backstreet Boys  ║")
print("╚" + "═" * 43 + "╝")
time.sleep(2)
print("\n  ▶ Mulai mainkan lagunya sekarang!\n")
time.sleep(3)

start = time.time()

lyrics = [
    # INTRO
    (0.0,  "section", "🎵 Intro - Brian"),
    (2.0,  "text",    "  🎶 Hmm... mmmh... yeah, yeah..."),

    # VERSE 1
    (13.0, "section", "Verse 1 - Brian & Howie"),
    (15.0, "text",    "  🎤 Baby, please try to forgive me"),
    (20.0, "text",    "  🎤 Stay here, don't put out the glow"),
    (25.0, "text",    "  🎤 Hold me now don't bother"),
    (28.0, "text",    "  🎤 If every minute it makes me weaker"),
    (33.0, "text",    "  🎤 You can save me from the man"),
    (36.0, "text",    "  🎤 That I've become, oh yeah..."),

    # CHORUS 1
    (42.0, "section", "✨ Chorus ✨"),
    (44.0, "text",    "  🌟 Looking back on the things I've done"),
    (49.0, "text",    "  🌟 I was trying to be someone"),
    (53.0, "text",    "  🌟 I played my part, kept you in the dark"),
    (58.0, "text",    "  💫 Now let me show you the shape of my heart"),

    # VERSE 2
    (66.0, "section", "Verse 2 - AJ, Kevin & Howie"),
    (68.0, "text",    "  🎤 Sadness is beautiful"),
    (72.0, "text",    "  🎤 Loneliness is trying to call you"),
    (77.0, "text",    "  🎤 So help me I can't wait there's more, oh no"),
    (82.0, "text",    "  🎤 Touch me now, don't bother"),
    (86.0, "text",    "  🎤 If I was thinkin' it makes me weaker"),
    (91.0, "text",    "  🎤 You can save me from the man I've become"),

    # CHORUS 2
    (98.0,  "section", "✨ Chorus ✨"),
    (100.0, "text",    "  🌟 Looking back on the things I've done"),
    (105.0, "text",    "  🌟 I was trying to be someone"),
    (109.0, "text",    "  🌟 I played my part, kept you in the dark"),
    (114.0, "text",    "  💫 Now let me show you the shape of my heart"),

    # BRIDGE
    (122.0, "section", "🌉 Bridge - Nick"),
    (124.0, "text",    "  💙 I'm here with my confession"),
    (128.0, "text",    "  💙 Got nothing to hide no more"),
    (132.0, "text",    "  💙 I don't know where to start"),
    (136.0, "text",    "  💙 But to show you the shape of my heart"),

    # BREAK
    (143.0, "section", "🔥 Break - All & Brian"),
    (145.0, "text",    "  🎵 I'm lookin' back on things I've done"),
    (149.0, "text",    "  🎵 I never wanna play the same old part"),
    (153.0, "text",    "  🎵 I'll keep you in the dark"),
    (157.0, "text",    "  🎵 Now let me show you the shape of my heart"),

    # FINAL CHORUS
    (164.0, "section", "🏆 Final Chorus - All"),
    (166.0, "text",    "  ⭐ Looking back on the things I've done"),
    (170.0, "text",    "  ⭐ I was trying to be someone"),
    (174.0, "text",    "  ⭐ I played my part, kept you in the dark"),
    (178.0, "text",    "  💥 Now let me show you the shape of my heart!"),
    (183.0, "text",    "  ⭐ Looking back on the things I've done"),
    (187.0, "text",    "  ⭐ I was trying to be someone"),
    (191.0, "text",    "  ⭐ I played my part, kept you in the dark"),
    (195.0, "text",    "  🎶 Now let me show you the shape of..."),

    # OUTRO
    (201.0, "section", "🎵 Outro - AJ"),
    (203.0, "text",    "  ♥  Show you the shape of my heart..."),
    (210.0, "text",    "  ♥  ♥  ♥"),
]

for item in lyrics:
    if item[1] == "section":
        wait_until(start, item[0])
        section_header(item[2])
    elif item[1] == "text":
        wait_until(start, item[0])
        type_text(item[2], 0.045)

print("\n╔" + "═" * 43 + "╗")
print("║        Thanks for listening! 💙          ║")
print("╚" + "═" * 43 + "╝\n")
