import time

TOLERANCE = 1.0

steps = [
    ("off", 5),
    ("on", 8),
    ("off", 2),
    ("on", 8),
    ("off", 2),
    ("on", 8),
    ("off", 2),
    ("on", 8),
    ("off", 2),
    ("on", 8),
    ("off", 2),
]

def get_key():
    user_input = input("> ").strip().lower()

    # FAIL if empty (just Enter)
    if user_input == "":
        print("\nFAIL: empty input detected")
        exit()

    # FAIL if more than one character or invalid character
    if user_input not in ("o", "f"):
        print("\nFAIL: invalid input detected")
        exit()

    return user_input

print("=" * 60)
print("FORBIDDEN SMART BULB RESET CEREMONY")
print("=" * 60)
print()
print("Controls:")
print("  o = ON")
print("  f = OFF")
print()
print("Any other input or empty input = instant failure")
print()

input("Press ENTER to begin...\n")

previous_time = time.time()

for i, (state, expected_duration) in enumerate(steps):
    expected_key = "o" if state == "on" else "f"

    print(f"\nStep {i + 1}")
    print(f"Wait {expected_duration}s, then type '{expected_key}'")

    user_input = get_key()
    current_time = time.time()

    elapsed = current_time - previous_time

    if user_input != expected_key:
        print("\nFAIL: wrong key")
        exit()

    if abs(elapsed - expected_duration) > TOLERANCE:
        print("\nFAIL: timing error")
        print(f"Elapsed: {elapsed:.2f}s (expected {expected_duration}s)")
        exit()

    print(f"Accepted ({elapsed:.2f}s)")
    previous_time = current_time

print("\nFINAL STEP")
print("Type 'o' immediately")

final_input = get_key()

if final_input == "o":
    print("\nyou did it you winner")
    print("The bulb flashes three times.")
else:
    print("\nFAIL: ritual incomplete")