from pydantic import BaseModel

class DomainRequest(BaseModel):
    business_description: str

class DomainResponse(BaseModel):
    suggestions: list
    status: str
    message: str = None