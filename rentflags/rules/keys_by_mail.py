from rentflags.core import Rule

RULE = Rule(
    id="keys-by-mail",
    title="Offers to mail you the keys",
    why="Keys promised by mail after payment often never arrive. Get them in person.",
    severity="high",
    patterns=(
        r"\b(mail|ship|courier|post)\b[^.!?]{0,20}\bkeys?\b",
        r"\bkeys?\b[^.!?]{0,30}\b(by|via) (mail|courier|post|fedex|ups|dhl)\b",
    ),
    bad_examples=(
        "I will mail you the keys once you pay.",
        "The keys will be sent via courier.",
    ),
    ok_examples=(
        "Pick up your keys at the front desk.",
        "Each unit has a mailbox.",
    ),
)
