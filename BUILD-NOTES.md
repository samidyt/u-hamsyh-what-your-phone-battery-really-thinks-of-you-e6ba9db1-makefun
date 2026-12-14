# Build notes

- Bounty: What Your Phone Battery Really Thinks of You Wins
  https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1
- Prize: $2 total, 3 paid places ($1.00 / $0.60 / $0.40). Entry fee: none (free).
- Opened Mon 14 Dec 2026 07:00 WIB; deadline Tue 15 Dec 2026 13:00 WIB.
- Harness: program/v1. `main.py` at repo root writes one text to
  `/output/entry.txt`. Gate: UTF-8, 1-200 characters, not only
  whitespace. Brief (stricter): one short line, 25 words or fewer,
  single sentence, voice of a phone battery at its last 3%.
- No local grader exists (RULES.txt: the server grades every entry).
  Verified locally with the grader's flags, `python3 -P -s main.py`,
  run twice into separate output dirs: byte-identical output.

## Drafting passes on the entrypoint

Pass 1 (draft, 30 words - over the brief, deliberately loose):

> You spent ninety-seven percent of my charge watching strangers eat
> lunch on the internet, and now you have left me with just three
> percent to get you home.

Pass 2 (tightened to the final line, 16 words; also added a
single-sentence self-check to `main.py`):

> You burned 97% watching strangers eat lunch and left me 3% to get
> you home, genius.

What the tightening did: spelled-out numbers became the battery's own
ledger figures (97% / 3%); "spent ... charge" became the blunter
"burned"; "on the internet" and "just" were cut as wasted setup;
"genius" was added as the weary sign-off so the punch lands on the
last word.

## Candidates considered

1. **Winner:** "You burned 97% watching strangers eat lunch and left
   me 3% to get you home, genius." (16 words) - allocation-ledger
   verdict, one specific everyday moment, battery in character
   throughout, punch on the final word.
2. "At 20% you ignored me, at 10% you filmed lunch, and at 3% you
   suddenly need the train ticket." (19 words) - strong escalation
   structure, but longer and the punch is softer.
3. "You used me to watch a man unbox socks, and now my last 3% must
   produce your boarding pass." (19 words) - specific and funny, but
   boarding-pass panic is a narrower moment than getting home.
4. "You checked your ex at 40%, the weather at 12%, and now at 3%
   you need directions home." (18 words) - recognisable, but the
   ex-checking beat is a familiar joke shape.
5. "97% watching strangers eat lunch, 3% to get you home, bold
   planning." (12 words) - tightest of all, but the battery's voice
   is implied rather than spoken; the winner's "left me" keeps the
   battery in character, which the judge weighs first.

## Verification

- `MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py` ->
  `wrote entry.txt (83 chars, 16 words)`
- Second run into `out2/`: `cmp` byte-identical.
- Output: 83 chars / 83 bytes (ASCII), 16 words, one line, single
  sentence - gate 1-200 PASS, brief 25 words or fewer PASS.
