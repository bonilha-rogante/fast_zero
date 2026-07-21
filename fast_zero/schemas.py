from pydantic import BaseModel


class Message(BaseModel):
    message: str


class HelloHtml(BaseModel):
    pass
