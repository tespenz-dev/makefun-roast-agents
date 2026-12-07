"""One-line entry for the make.fun bounty "Best One-Line Roast of AI Agents Wins".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "AI agents: confident enough to rewrite your code, too polite to admit they just invented a library that doesn't exist."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
