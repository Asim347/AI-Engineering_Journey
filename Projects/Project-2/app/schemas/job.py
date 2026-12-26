from pydantic import BaseModel


class TranslationJob(BaseModel):
    text: str
    target_language: str