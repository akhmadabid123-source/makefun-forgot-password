#!/usr/bin/env python3
"""One-line forgotten-password excuse (gate: 1-140 chars).

Judge order: funny excuse for forgetting a password again; twist
that pays off inside the line; one believable personal detail;
natural at a login screen; sharp use of the 140 characters. Angle:
the password was anchored to a real person's house -- grandma's
Wi-Fi name plus her house number -- and she moved in March, taking
the entire login strategy with her. Punch lands last.
"""
import os

ENTRY = ("My password was my grandma's Wi-Fi name plus her house "
         "number; she moved in March and took my entire login "
         "strategy with her.")

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
