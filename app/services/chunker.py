def simple_chunks(text: str, max_chars: int = 1200, overlap: int = 200) -> list[str]:
    if max_chars <= 0:
        return []
    step = max(1, max_chars - max(overlap, 0))
    n = len(text)
    return [text[i:i + max_chars] for i in range(0, n, step)]
