"""Empty Mug, 3 PM: The Refill Text.

Drafts considered (all under the 159-character gate):
1. 3pm. I'm empty, your spreadsheet is winning, and the kettle just
   looked away. Refill me before we both reply-all in lowercase.
2. It's 3pm and I'm running on fumes and a coffee ring. One refill
   and I'll stop echoing every time you sigh.
3. u up? It's your mug. It's 3pm, I'm empty, and your 4pm meeting
   just RSVP'd 'maybe'. Coffee. Now. Please.
4. 3pm. I'm empty. Refill me in five minutes or I tell the kettle
   you've been microwaving yesterday's coffee. I saw. I always see.
5. It's 3pm, I'm empty, and you've read the same email three times.
   Refill me - I'll hold the coffee, you hold it together till five.
6. 3pm check-in: I'm empty, you're blinking in slow motion, and the
   4pm call has cameras on. Coffee me before it starts.
7. 3pm. I'm empty, and you're about to reply 'per my last email.'
   Refill me first - one of us should stay professional.

The winner keeps draft 7's office-specific threat, tightened so the
last beat lands on a single bitter/not-you twist.
"""

import os

ENTRY = (
    "It's 3pm, I've been empty since lunch, and you're one sigh "
    "from replying 'per my last email.' Refill me, please \u2014 "
    "let the coffee be bitter, not you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
