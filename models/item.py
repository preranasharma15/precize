from pydantic import BaseModel

class Item(BaseModel):
    itemId: str
    qty: int
