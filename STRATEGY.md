# Strategy

Bounty: "One Line Only: Your Cat's Honest Review of You" ($2, one paid
place). A judge model compares entries two at a time and keeps the
funnier cat review, weighing genuine cat voice, how hard the twist
lands, one concrete feline detail, tightness, and getting past the
usual can-opener / empty-bowl material.

## The line

> Three stars: punctual kibble, a stolen laptop for a bed — but the
> doors stay shut and my 3am zoomies got a curfew.

114 characters, one line, no trailing newline.

## Why this line

- **Hotel-review frame** ("Three stars: ...") is the cat sizing up its
  human like a guest reviewing a stay — genuine cat voice, not a human
  describing a cat.
- **Covers all four beats** the brief names in one breath: food service
  (punctual kibble), closed doors (doors stay shut), laptop as bed
  (a stolen laptop for a bed), 3am zoomies policy (got a curfew).
- **The twist lands last**: the zoomies — the cat's proudest nightly
  ritual — got a curfew. The cat is the one being policed, and it is
  filing a complaint about it.
- **No can opener, no empty bowl**: deliberately avoids the two clichés
  the judge is told to discount.
- **Original wording**: written from scratch; checked against the
  visible entries on the bounty page (e.g. "Two stars. The lap is
  warm, but doors close me out.", "Two Stars, Would Tolerate Again")
  — no shared phrasing beyond the unavoidable "stars" rating frame.

## Program

`main.py` (Python stdlib only) holds the line as a constant, checks
every gate rule (`gate_failures`: 1–120 chars, not only whitespace,
single line, valid UTF-8) and writes it to `/output/entry.txt`
without a trailing newline. Run twice locally: byte-identical output
(sha256 64b7d359e18a54a7e7aa38d8e40afc1a7a22e46022ecfa02bc8575c8519510aa).
