from rentflags.core import Rule

RULE = Rule(
    id="landlord-away",
    title="Landlord says they are away and cannot show the place",
    why="Being abroad is a common excuse for never meeting you or opening the door.",
    severity="medium",
    patterns=(
        r"\b(i am|i'm|we are|we're) (currently |now )?(out of (the )?(country|town|province)|abroad|overseas)\b",
        r"\b(can't|cannot|can not|unable to) (show|meet)\b",
    ),
    bad_examples=(
        "I am currently out of the country for work.",
        "I'm overseas so I cannot show the unit.",
    ),
    ok_examples=(
        "Great for students from abroad.",
        "I can show the unit any evening.",
    ),
)
