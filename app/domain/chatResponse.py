from typing import Any, List, Optional
from pydantic import BaseModel

from app.domain.citation import Citation


class ChatResponse(BaseModel):
    """
    Represents the response from a chat interaction.

    Attributes:
        answer (str): The generated answer from the chat model.
        citations (List[Citation]): A list of citations supporting the answer. Defaults to an empty list.
        usage (Optional[dict[str, Any]]): Optional usage statistics, such as token counts or timings.
        prompt_id (str): Identifier of the prompt used to generate the response.
        prompt_rev (int): Revision number of the prompt.
        request_id (str): Unique identifier for the chat request.
    """
    answer: str
    citations: List[Citation] = []
    usage: Optional[dict[str, Any]] = None  # tokens, timings
    prompt_id: str
    prompt_rev: int
    request_id: str