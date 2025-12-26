from typing import Literal, Optional
from pydantic import BaseModel

ActionType = Literal[
    "goto", "click", "type", "wait", "scroll", "extract_text", "done"
]

class BrowserAction(BaseModel):
    action: ActionType
    url: Optional[str] = None
    selector: Optional[str] = None
    text: Optional[str] = None
    seconds: Optional[int] = None
