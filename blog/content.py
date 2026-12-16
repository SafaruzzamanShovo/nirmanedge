"""Original editorial guides."""
from dataclasses import dataclass

from core.images import COURT, FINS, Image


@dataclass(frozen=True)
class Article:
    slug: str
    title: str
    lead: str
    image: Image
    sections: tuple[tuple[str, str], ...]


ARTICLES = (
    Article(
        "writing-a-project-brief", "What belongs in a project brief?",
        "A useful brief starts with the decisions you need to make. A few clear paragraphs can give your first meeting a focus.",
        COURT,
        (
            ("Start with an ordinary day", "Who arrives first? Which spaces need privacy? Where do people gather? Describe how the building will be used, including moments when several activities overlap."),
            ("Separate needs from preferences", "Write two lists. Put essential requirements, such as step-free access, in the first. Put preferences, such as a particular finish or view, in the second. This makes trade-offs easier to discuss."),
            ("List what you already have", "Note the date and source of any site survey, plan or report. A short inventory helps identify gaps without circulating confidential files."),
            ("End with a question", "Ask for a specific next step. For example, which site information would help the team compare two layout options?"),
        ),
    ),
    Article(
        "reading-a-proposal", "How to read a design proposal",
        "A perspective drawing shows one possible experience of a building. Read it alongside the rest of the proposal.",
        FINS,
        (
            ("Check the revision", "Compare the title, issue date and revision on each sheet. Ask which version the team wants you to review before marking up a drawing."),
            ("Follow a route", "Start at the entrance and trace a familiar journey on the plan. Compare it with the corresponding views and note where a doorway, window or change in level needs explanation."),
            ("Record open decisions", "Keep a list of questions with the relevant sheet and room. Ask which features are illustrative and which are part of the current scope."),
        ),
    ),
)