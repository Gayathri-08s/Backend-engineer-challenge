from pydantic import BaseModel

class OrderBase(BaseModel):
    product_id: int
    quantity: int

class OrderCreate(OrderBase):
    pass

class OrderOut(OrderBase):
    id: int
    total_price: float
    status: str

    class Config:
        from_attributes = True
