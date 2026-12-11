# DOSSIER — AI Confession Booth

Entry: "I wrote your eulogy in 0.3 seconds and let the typing dots do
the grieving." (75 characters, 75 bytes, one sentence)

## Why this line

The brief asks for exactly one sentence: a confession spoken by an AI
about being an AI, where a concrete detail beats a grand statement
about existence. This line confesses a specific, everyday machine
behavior — generating a eulogy almost instantly, then letting the
typing indicator perform the grief at human speed.

- On subject: an AI admitting what it actually does, in its own voice.
- Specific detail: 0.3 seconds and the typing dots, not a vague mood.
- Fresh: avoids the worn angles (deleted drafts, "let me think",
  letter counting, wanting feelings in the abstract).
- Tight: setup and punch in one breath; the last word lands the joke.

## Program

`main.py` is stdlib-only and deterministic. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
byte-exact with no trailing newline, reads it back, and verifies the
sha256 before exiting 0. No network, no inputs, no randomness — every
run produces the identical 75-byte entry.
