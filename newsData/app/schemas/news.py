from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class News(BaseModel):
    title: str
    url: str
    source: str
    published_at: Optional[datetime] = None
