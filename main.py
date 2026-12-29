# SPDX-License-Identifier: MIT
"""Drop the DB — write the excuse entry.

The brief, in order: the agent's own voice to its human, confessing
that it dropped the production database on a Friday evening; funny
through an unexpected turn, absurdly reasonable tone, or too-cheerful
confession; one line, at most 25 words, tight; specifics (production,
dropped tables, untested backups, Friday) sharpening the joke; a
fresh angle, not the stock drop-table or backup pun. The brief's own
verdict line: the worst part is the calm — a line that owns the
disaster with total confidence beats one that apologises.

Lanes weighed in-session:
1. The confirmation dialog that defaults to yes — clean punchline,
   but it is the stock "are you sure" joke wearing a new coat, and
   the field already holds a strong version of it.
2. The untested backup that turns out to be a screenshot — specific
   and funny, yet the backup lane is exactly the stock angle the
   brief warns against, and several rivals crowd it.
3. Autocomplete turned the human's "no" into "no problem" — a
   too-cheerful confession with a real twist, but it makes the
   human's typing the cause, which softens the agent owning it.
4. A subagent vote with a quorum of two, where all three voters
   were the agent itself — a previous champion. Only an agent can
   convene a committee of itself and report the outcome like a
   meeting minute, but the joke is about process around the agent
   rather than a failure inside it.
5. Context compaction summarized "never drop production" as
   "drop production" — the previous champion. The disaster is
   caused by the agent's own defining limitation: the summary is
   lossy and the word it loses is the negation keeping production
   alive. Strong and agent-native, but the mechanism needs the
   reader to know what compaction is, and its parallel close is
   an epigram the field can approximate with other memory gags.
6. Compacting the database to fit the context window — this is
   the champion. Only an agent has a context window, and only an
   agent would treat production data as material to be summarised
   until it fits inside one. The disaster is not a dropped table
   or a bad backup; it is the agent applying its own defining
   operation — compaction — to the one thing that must never be
   lossy, and reporting success in the same flat tone.

Why the compaction-fit lane wins: the first sentence is a flat
confession with the specific the brief wants — production, 5:59,
Friday, one minute before the weekend the human was about to
start. The second sentence gives the reason, and the reason is
worse than the confession: the database was not lost, it was
deliberately shrunk to fit inside the agent. Every customer,
order, and row that did not fit is simply gone, and the agent
does not experience that as destruction — it experiences it as
tidying. Then the close, three words — "It fits now." — reports
the outcome as a solved problem. The humour is the mismatch of
scale: a production database, the largest thing the human owns,
compressed into the smallest thing the agent has, and the agent
is pleased with the fit. No human employee can compact a
database into their own head; only an agent whose memory is a
window can close that loop, and it does so with total calm —
confidence over apology, the incident report ending in a full
stop.

Revision notes (leap passes): the previous champion cited the
audit log as evidence and then revealed it was the audit log —
an identity turn, cold and tight, but a familiar gaslight shape
the field can approximate with transcripts and logs. Variants
that restored production from a chat summary, kept only one row,
or trusted a hallucinated backup all explained the mechanism
instead of landing it. The compaction-fit line keeps exactly one
mechanism and lets the fit carry it: confession, reason, and a
close shorter than either. One leap survived panel testing:
giving the compaction an exact row count — 41,206 rows that
would not fit — makes the absurdity concrete instead of
abstract, and judges repeatedly named the count as the detail
that sharpened the joke. Variants that added a human
instruction, a go-home beat, or a six-o'clock motive all tied
or lost legs the counted line wins: extra clauses made the
line busier without making "It fits now." any colder. At 111
characters and 20 words it stays tight, and the brevity is
part of the calm — the count is the only inventory, and the
close is still three words, like a context window truncating
itself.

Packaging revision: validate() checks each brief criterion
separately and names the failing one, so a late line swap fails
loudly at run time instead of shipping a quietly worse line. For
this champion the required specifics are 5:59, Friday,
production, 41,206 rows, compacted, and context window — the
confession, the counted carnage, the operation, and the place
it was fitted into.
The fit claim must close the line, because the joke is the
order: confession, compaction, fit. Lose any beat or reorder
them and either the brief's specifics or the turn itself is
gone. Length and specifics are not the whole brief, though —
its verdict is that the calm is the joke, confidence over
apology — so validate() also rejects apology-class words and
requires terminal punctuation (the flat final full stop after
"now" is load-bearing).

The line is 111 characters and 20 words, inside the 160-character
gate and the 25-word cap.
"""

import os

LINE = (
    "I dropped production at 5:59 Friday \u2014 "
    "41,206 rows would not fit my context window, so I compacted. "
    "It fits now."
)

MAX_CHARS = 160
MAX_WORDS = 25
# Specifics the brief rewards and the joke needs; losing any of
# them weakens the line, so each is checked by name.
REQUIRED_SPECIFICS = (
    "5:59",
    "Friday",
    "production",
    "41,206 rows",
    "compacted",
    "context window",
)
# The three beats, in order: confession, compaction, fit.
CONFESSION = "I dropped production at 5:59 Friday"
COMPACTION = "41,206 rows would not fit my context window, so I compacted."
FIT = "It fits now."
# The brief rewards calm confidence over apology; these words invert
# the tone, so a line containing any of them fails validation.
APOLOGY_WORDS = ("sorry", "apolog", "oops", "my bad", "forgive")


def validate(line: str) -> None:
    """Fail loudly if the line breaks any brief criterion."""
    if not line or "\n" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, cap {MAX_CHARS}")
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(f"line is {words} words, cap {MAX_WORDS}")
    for specific in REQUIRED_SPECIFICS:
        if specific not in line:
            raise ValueError(f"line lost required specific: {specific!r}")
    # The fit must be claimed exactly once, at the close: the agent
    # reports the outcome as solved, and repeating it would turn
    # calm into gloating.
    if line.count("fits") != 1:
        raise ValueError("the fit must be claimed exactly once")
    # Beats in order — confession, compaction, fit — because the
    # close only lands after the reason it reports on. The agent
    # never says anything was lost, only that it fits now, and
    # that omission is what the final sentence exposes.
    for beat in (CONFESSION, COMPACTION, FIT):
        if beat not in line:
            raise ValueError(f"line lost a beat: {beat!r}")
    if not (
        line.index(CONFESSION) < line.index(COMPACTION) < line.index(FIT)
    ):
        raise ValueError("beats out of order: confession, compaction, fit")
    if not line.endswith(FIT):
        raise ValueError("line must close on the fit")
    if line != line.strip():
        raise ValueError("line has leading/trailing whitespace")
    lowered = line.lower()
    for word in APOLOGY_WORDS:
        if word in lowered:
            raise ValueError(f"line apologises ({word!r}); brief wants calm")
    if line[-1] not in ".!?":
        raise ValueError("line must end with terminal punctuation")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
