from rentflags.core import Rule

RULE = Rule(
    id="pressure",
    title="Pushes you to pay quickly",
    why="Urgency is used to stop you checking. Real landlords can be busy too, so weigh this with other signs.",
    severity="low",
    patterns=(
        r"\b(pay|deposit|send|e-?transfer)\b[^.!?]{0,40}\b(today|tonight|right now|immediately|asap)\b",
        r"\b(many|lots of|several) (other )?people (are )?(interested|waiting)\b",
    ),
    bad_examples=(
        "Send the deposit today to hold it.",
        "Many other people are interested.",
    ),
    ok_examples=(
        "Available immediately.",
        "The deposit is due at signing.",
    ),
)
