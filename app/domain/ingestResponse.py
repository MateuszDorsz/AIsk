from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class IngestResponse(BaseModel):
    """
    Represents the response returned after ingesting a document or a batch of documents.

    Attributes:
        success (bool): Indicates whether the ingestion was successful. Serialized as 'ok'.
        document_id (str): The unique identifier of the ingested document. Serialized as 'doc_id'.
        chunk_count (int): The number of chunks created from the document. Serialized as 'chunks'.
        request_id (str): The unique identifier for the ingestion request.
        bytes_received (Optional[int]): The number of bytes received during ingestion, if available.
        duration_ms (Optional[int]): The duration of the ingestion process in milliseconds, if available.
        deduped_chunks (Optional[int]): The number of deduplicated chunks, if applicable.
        metadata (Optional[Dict[str, Any]]): Additional metadata related to the ingestion.
        warnings (List[str]): A list of warnings generated during ingestion.
    """

    success: bool = Field(..., alias="ok")
    document_id: str = Field(..., alias="doc_id")
    chunk_count: int = Field(..., alias="chunks")

    request_id: str
    bytes_received: Optional[int] = None
    duration_ms: Optional[int] = None
    deduped_chunks: Optional[int] = None
    metadata: Optional[Dict[str, Any]] = None
    warnings: List[str] = []