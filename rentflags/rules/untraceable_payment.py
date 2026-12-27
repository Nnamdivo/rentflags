from rentflags.core import Rule

RULE = Rule(
    id="untraceable-payment",
    title="Asks for a payment that is hard to reverse",
    why="Gift cards, crypto and wire services are very hard to get back once sent.",
    severity="high",
    patterns=(
        r"\b(pay|send|deposit|payment)\b[^.!?]{0,40}\b(gift cards?|bitcoin|crypto|western union|moneygram)\b",
    ),
    bad_examples=(
        "Please send the deposit by Western Union.",
        "You can pay with gift cards.",
    ),
    ok_examples=(
        "Rent is paid by monthly cheque.",
        "There is a Western Union across the street.",
    ),
)
