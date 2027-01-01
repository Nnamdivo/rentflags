from rentflags.core import Rule

_LEASE = r"(?:written )?(?:lease|rental agreement|tenancy agreement)"
# A qualification such as "before the viewing" can change the meaning.
_END = r"(?=[.!?,;:]|$)"

RULE = Rule(
    id="no-written-lease",
    title="Offers to skip a written lease",
    why="Without a written agreement, it can be hard to show what rent or deposit you agreed to.",
    severity="low",
    patterns=(
        rf"\bno {_LEASE} (is )?(needed|required|necessary){_END}",
        rf"\bno need to sign (a |the )?{_LEASE}{_END}",
        rf"\b(we|i) (don't|do not|won't|will not) (provide|use|offer) (a )?{_LEASE}{_END}",
        rf"\b(verbal|oral) (agreement|lease) (only|is enough|is sufficient|will do){_END}",
    ),
    bad_examples=(
        "No lease needed. You can move in on Monday.",
        "No written rental agreement is required.",
        "We don't provide a written lease.",
        "For this room, a verbal agreement is enough.",
        "There is no need to sign a tenancy agreement.",
    ),
    ok_examples=(
        "No lease fee is required.",
        "No long-term lease required. We sign a month-to-month agreement.",
        "No lease needed before the viewing. We sign it afterwards.",
        "No lease required to apply.",
        "No lease required to schedule a tour.",
        "We do not provide a written lease until the viewing.",
        "A verbal agreement is enough to book a tour.",
        "A verbal agreement is not enough. Please sign the lease.",
        "I will provide a written lease when you move in.",
    ),
)
