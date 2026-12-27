from rentflags.core import Rule

RULE = Rule(
    id="pay-before-viewing",
    title="Wants money before you have seen the place",
    why="Scammers often take deposits on homes they do not own or that do not exist.",
    severity="high",
    patterns=(
        r"\b(deposit|payment|pay|e-?transfer)\b[^.!?]{0,40}\bbefore\b[^.!?]{0,20}\b(viewing|showing|tour|visit)\b",
        r"\b(deposit|payment)\b[^.!?]{0,30}\bto (book|schedule|arrange) (a |the |your )?(viewing|showing|tour)\b",
    ),
    bad_examples=(
        "A deposit is required before any viewing.",
        "Send a $200 deposit to book a viewing.",
    ),
    ok_examples=(
        "Viewings are free. The deposit is due when you sign the lease.",
        "Message me to book a viewing.",
    ),
)
