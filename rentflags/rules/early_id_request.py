from rentflags.core import Rule

RULE = Rule(
    id="early-id-request",
    title="Asks you to send sensitive ID",
    why="A passport or SIN sent to a stranger can be used for identity theft.",
    severity="medium",
    patterns=(
        r"\b(send|email|text|provide)\b[^.!?]{0,40}\b(passport|social insurance number|driver'?s licen[cs]e)\b",
        r"\b(send|email|text|provide)\b[^.!?]{0,40}\b(?-i:SIN)\b",
    ),
    bad_examples=(
        "Please send a photo of your passport to apply.",
        "Email me your SIN.",
    ),
    ok_examples=(
        "We will never ask for a passport.",
        "Send me a message with your move-in date.",
    ),
)
