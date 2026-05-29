from typing import Annotated, TypedDict
from langgraph.graph import add_messages

class State(TypedDict):
    messages : Annotated[list, add_messages]
    topic: str
    research: str
    human_ok: bool