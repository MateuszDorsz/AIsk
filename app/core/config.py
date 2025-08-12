from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    port: int = 8000
    ollama_base_url: str = "http://127.0.0.1:11434"
    chat_model: str = "ollama:llama3.1:8b"
    embedding_model: str = "nomic-embed-text:latest"
    top_k: int = 6
    chroma_path: str = "./.chroma"

    class Config:
        env_file = ".env"

settings = Settings()