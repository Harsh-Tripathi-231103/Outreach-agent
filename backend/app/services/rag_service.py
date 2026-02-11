from dataclasses import dataclass


@dataclass
class RAGAnswer:
    answer: str
    citations: list[str]


def answer_faq(question: str, locale: str = 'en', program: str | None = None) -> RAGAnswer:
    # MVP stub with deterministic answer and citation.
    return RAGAnswer(
        answer='You can start with registration, then complete eligibility and document steps with support.',
        citations=['kb/programs/general_faq_v1#chunk_03'],
    )
