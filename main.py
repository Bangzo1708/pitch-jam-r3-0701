from pathlib import Path

PITCH = """Name: Echo Ledger
Hook: You rob the same 37-second vault, then your last seven runs clock in as guards who catch you by walking your exact winning routes.
Core loop: In the first 30 seconds, sprint a one-screen vault, grab 3 brass keys, slip 11 laser doors, and escape before your recorded self cuts you off at the ledger.
Why replay: Each escape adds a ghost and lets you retire one of seven, choosing which patrol to keep; daily layouts shuffle key order, so yesterday's 29.4-second route becomes today's worst guard.
"""

def main() -> None:
    output = Path("/output/entry.txt")
    output.write_text(PITCH, encoding="utf-8")

if __name__ == "__main__":
    main()
