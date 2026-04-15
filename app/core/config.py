from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    MONGO_URI: str = "mongodb+srv://<username>:<password>@rag.sesisxh.mongodb.net/?appName=rag"
    MONGO_DB_NAME: str = "rag_db"
    COLLECTION_NAME: str = "chunks"
    EMBEDDING_MODEL: str = "BAAI/bge-large-en-v1.5"  

    class Config:
        env_file = ".env"

settings = Settings()