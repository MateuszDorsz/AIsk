from typing import Optional
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Represents a request for a chat operation.

    Attributes:
        question (str): The user's question. Must be at least 1 character long.
        space (str): The workspace or context for the chat. Defaults to "default".
        top_k (Optional[int]): The maximum number of top results to return. Must be between 1 and 200, inclusive.
        prompt_id (str): Identifier for the prompt template. Defaults to "default".
        prompt_rev (int): Revision number of the prompt. Defaults to 1.
    """
    question: str = Field(..., min_length=1)
    space: str = "default"
    top_k: Optional[int] = Field(None, ge=1, le=200)
    prompt_id: str = "default"
    prompt_rev: int = 1