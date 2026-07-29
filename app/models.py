from pydantic import BaseModel, Field
from typing import List

class UserQuestion(BaseModel):
    question: str

class Reference(BaseModel):
    title: str
    url: str

class Evaluation(BaseModel):
    grounded: bool
    hallucination: bool
    style_score: int
    grounding_score: int
    overall_score: float
    feedback: str

class ChatResponse(BaseModel):
    answer: str
    references: List[Reference]
    evaluation: Evaluation
