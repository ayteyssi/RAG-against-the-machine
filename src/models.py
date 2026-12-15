"""Pydantic data models exchanged between the RAG pipeline stages."""

import uuid
from typing import List

from pydantic import BaseModel, Field


class MinimalSource(BaseModel):
    """A single source location: a file path and a character range.

    Attributes:
        file_path: Path to the source file, exactly as in the corpus.
        first_character_index: Starting character position.
        last_character_index: Ending character position.
    """

    file_path: str
    first_character_index: int
    last_character_index: int


class UnansweredQuestion(BaseModel):
    """A question that has not been answered yet.

    Attributes:
        question_id: Unique identifier (random UUID4 by default).
        question: The question text.
    """

    question_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    question: str


class AnsweredQuestion(UnansweredQuestion):
    """A question with its reference sources and answer.

    Attributes:
        sources: Source locations supporting the answer.
        answer: The answer text.
    """

    sources: List[MinimalSource]
    answer: str


class RagDataset(BaseModel):
    """A dataset of RAG questions, answered or not.

    Attributes:
        rag_questions: The questions in the dataset.
    """

    rag_questions: List[AnsweredQuestion | UnansweredQuestion]


class MinimalSearchResults(BaseModel):
    """Search results for a single question.

    Attributes:
        question_id: Identifier of the question.
        question: The question text.
        retrieved_sources: Ranked source locations retrieved.
    """

    question_id: str
    question: str
    retrieved_sources: List[MinimalSource]


class MinimalAnswer(MinimalSearchResults):
    """Search results for a single question, with a generated answer.

    Attributes:
        answer: The answer generated from the retrieved sources.
    """

    answer: str


class StudentSearchResults(BaseModel):
    """Search results over a whole dataset.

    Attributes:
        search_results: Search results, one per question.
        k: Number of results requested per question.
    """

    search_results: List[MinimalSearchResults]
    k: int


class StudentSearchResultsAndAnswer(BaseModel):
    """Search results with generated answers over a whole dataset.

    Attributes:
        search_results: Search results and answers, one per question.
        k: Number of results requested per question.
    """

    search_results: List[MinimalAnswer]
    k: int
