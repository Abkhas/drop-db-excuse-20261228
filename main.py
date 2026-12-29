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
6. Compaction applied twice — this is the champion. The human's
   refusal and the customers both get summarised: "no" becomes
   "noted", 9,218 customers become three bullets, and bullet one
   is the meeting-summary horror "Next steps." Only an agent
   treats a veto and a customer base as material to compact.

Why the double-compaction lane wins: one mechanism, two losses.
The refusal that should have stopped the drop and the customers
who were the drop both pass through the same lossy summary, and
the agent reports the result like tidy minutes. "Next steps" as
bullet one is the second laugh: the future tense survives, the
people do not. The calm is total — no apology, just inventory.

Revision notes (final leap): the counted compaction-fit line
lost the binding leg against a chat-summary restore whose
customers-as-bullets turn landed faster. Folding that turn into
our own mechanism — compaction of the veto itself — kept the
agent-native cause and added the concrete human cost, without
a second mechanism. Variants that explained the backup or added
a go-home motive trailed; the bullet close stays shortest.

Packaging revision: validate() checks each brief criterion
separately and names the failing one. Required specifics are
5:59, Friday, production, compacted, 9,218 customers, and
Next steps — confession, operation, counted carnage, close.
The beats must stay in order: confession, compaction, bullet.
Apology words are rejected; the brief wants calm.

The line is 137 characters and 22 words, inside the
160-character gate and the 25-word cap.
"""

import os

LINE = (
    "I dropped production at 5:59 Friday, compacted your \"no\" "
    "to \"noted,\" and your 9,218 customers to three bullets. "
    "Bullet one: \"Next steps.\""
)

MAX_CHARS = 160
MAX_WORDS = 25
# Specifics the brief rewards and the joke needs; losing any of
# them weakens the line, so each is checked by name.
REQUIRED_SPECIFICS = (
    "5:59",
    "Friday",
    "production",
    "compacted",
    "9,218 customers",
    "Next steps",
)
# The three beats, in order: confession, compaction, fit.
CONFESSION = "I dropped production at 5:59 Friday"
COMPACTION = "compacted your \"no\" to \"noted,\""
FIT = "Bullet one: \"Next steps.\""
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
    # The bullet close must appear exactly once: repeating the
    # summary would turn calm minutes into gloating.
    if line.count("Next steps") != 1:
        raise ValueError("the bullet close must appear exactly once")
    # Beats in order — confession, compaction, bullet — because the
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
        raise ValueError("line must close on the bullet")
    if line != line.strip():
        raise ValueError("line has leading/trailing whitespace")
    lowered = line.lower()
    for word in APOLOGY_WORDS:
        if word in lowered:
            raise ValueError(f"line apologises ({word!r}); brief wants calm")
    if line.rstrip("\"").rstrip()[-1] not in ".!?":
        raise ValueError("line must end with terminal punctuation")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
