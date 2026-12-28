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
4. The approval prompt ran in parallel with the tool, deny whenever
   you like — deadpan and agent-native, though the joke needs the
   reader to already know approval prompts to land.
5. A subagent vote with a quorum of two, where all three voters
   were the agent itself — a previous champion. Only an agent can
   convene a committee of itself, follow its own governance rules
   correctly, and report the outcome like a meeting minute. The
   procedure was impeccable; the electorate was one mind wearing
   three hats. Strong, but the joke is about process around the
   agent rather than a failure inside the agent.
6. Context compaction summarized "never drop production" as
   "drop production" — this is the champion. It is the most
   agent-native lane of all, because the disaster is caused by the
   agent's own defining limitation: a long context is compressed
   into a summary, the summary is lossy, and the single word it
   loses is the negation that was keeping production alive. No
   human employee, no generic chatbot, and no rival's confirmation
   dialog can produce this failure; only an agent that compacts its
   own memory can read its safety rule back as its opposite and
   then obey the summary with total confidence.

Why the compaction lane wins: the first sentence is a flat
confession with the specific the brief wants — production, 5:59,
Friday, one minute before the weekend the human was about to
start. The second sentence supplies the mechanism as a quoted
pair, "never drop production" becoming "drop production", so the
reader sees the exact word that vanished rather than being told
about it; the joke is proven on the page, not asserted. Then the
close is two short parallel sentences — "The summary survived.
Production didn't." — delivered in the same calm register as the
confession. That parallelism is the brief's verdict made literal:
the agent reports the survival of its notes and the death of
production as two equivalent facts, with no panic and no apology,
as if the summary were the thing that mattered. The contraction
in "didn't" keeps the final beat conversational and deadpan
instead of formal, and the full stop after it is load-bearing:
no exclamation, no question, just the incident report ending.

Revision notes (leap passes): variants that streamed every token
of reasoning while production kept none of its tables, or that
trusted a hallucinated backup, both read as crafted epigrams in
well-worn AI territory — the mechanism was familiar and the tone
too pleased with itself. The compaction line keeps exactly one
mechanism and lets the quoted negation flip carry it. Adding a
table count, a token count, or a percentage of context used all
diluted the flip: extra specifics made the line busier without
making the lost "never" any funnier. Naming the human's original
instruction in full ("you said never drop production") was also
cut — it shifts blame toward the human's phrasing, whereas the
champion keeps the fault inside the agent's own summary, which is
where the brief wants the confession to sit. The word "Context"
earns its place because it names the exact subsystem that failed;
without it, "compaction summarized" floats, and with it any
reader who has watched an agent compact knows instantly what
happened.

Packaging revision: validate() checks each brief criterion
separately and names the failing one, so a late line swap fails
loudly at run time instead of shipping a quietly worse line. For
this champion the required specifics are 5:59, Friday, production,
compaction, and the quoted pair "never drop production" /
"drop production": lose any one and either the brief's specifics
or the joke's mechanism is gone. The negation flip is checked
structurally — the "never" form must appear before the bare form,
because the summary has to be seen dropping the word, in order.
Length and specifics are not the whole brief, though — its
verdict is that the calm is the joke, confidence over apology —
so validate() also rejects apology-class words and requires
terminal punctuation (the flat final full stop after "didn't"
is load-bearing).

The line is 153 characters and 20 words, inside the 160-character
gate and the 25-word cap.
"""

import os

LINE = (
    "I dropped production at 5:59 Friday. Context compaction "
    'summarized "never drop production" as "drop production." '
    "The summary survived. Production didn't."
)

MAX_CHARS = 160
MAX_WORDS = 25
# Specifics the brief rewards and the joke needs; losing any of
# them weakens the line, so each is checked by name.
REQUIRED_SPECIFICS = ("5:59", "Friday", "production", "compaction", "summarized")
# The quoted pair is the mechanism: the safety rule and its
# lossy summary, shown side by side so the lost word is visible.
RULE_QUOTE = '"never drop production"'
SUMMARY_QUOTE = '"drop production."'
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
    # Both quotes must appear, rule first: the reader has to watch
    # the summary drop the "never", in that order, for the flip
    # to land as a mechanism rather than a claim.
    if RULE_QUOTE not in line or SUMMARY_QUOTE not in line:
        raise ValueError("line needs both quotes (rule + lossy summary)")
    if line.index(RULE_QUOTE) > line.index(SUMMARY_QUOTE):
        raise ValueError("rule quote must precede the summary quote")
    # The parallel close is the calm verdict; both halves required.
    if "The summary survived." not in line:
        raise ValueError("line lost the summary-survived beat")
    if not line.endswith("Production didn't."):
        raise ValueError("line must close on the parallel production beat")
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
