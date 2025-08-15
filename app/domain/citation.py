from typing import Optional
from pydantic import BaseModel


class Citation(BaseModel):
    """
    Represents a citation with optional source, ordinal, and snippet information.

    Attributes:
        id (str): Unique identifier for the citation.
        source (Optional[str]): The source from which the citation is derived.
        ordinal (Optional[int]): The order or position of the citation.
        snippet (Optional[str]): A text snippet or excerpt from the source.
    """
    id: str
    source: Optional[str] = None
    ordinal: Optional[int] = None
    snippet: Optional[str] = None