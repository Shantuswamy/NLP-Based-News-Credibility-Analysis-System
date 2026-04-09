from pydantic import BaseModel ,Field
from typing import Annotated ,Optional


class NewInput(BaseModel):
    text : Annotated[str,Field(...,description="Enter the sequence of string")]



