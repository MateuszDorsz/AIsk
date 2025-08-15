from pydantic import BaseModel


class StreamChunk(BaseModel):
    """
    Represents a chunk of a data stream.

    Attributes:
        delta (str): The content or data fragment of the stream chunk.
        done (bool): Indicates if this is the final chunk in the stream. Defaults to False.
        request_id (str): Identifier for the request associated with this stream chunk.
    """
    delta: str
    done: bool = False
    request_id: str