from pydantic import BaseModel

class ConvertRequest(BaseModel):
    content: str