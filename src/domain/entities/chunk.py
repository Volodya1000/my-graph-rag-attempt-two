from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    doc_id: str
    text: str
    chunk_number_in_doc: int

    # информация от docling parser
    start_page: int
    end_page: int

    def __post_init__(self):
        # --- doc_id ---
        if not self.doc_id or not self.doc_id.strip():
            raise ValueError("doc_id must be a non-empty string")

        # --- text ---
        if not self.text or not self.text.strip():
            raise ValueError("text must be non-empty")

        # --- chunk number ---
        if self.chunk_number_in_doc < 0:
            raise ValueError(
                "chunk_number_in_doc must be >= 0"
            )

        # --- pages ---
        if self.start_page <= 0:
            raise ValueError("start_page must be >= 1")

        if self.end_page <= 0:
            raise ValueError("end_page must be >= 1")

        if self.end_page < self.start_page:
            raise ValueError(
                "end_page cannot be smaller than start_page"
            )
