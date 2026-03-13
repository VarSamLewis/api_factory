from pydantic import BaseModel 
from typing import List

class SaleResponse(BaseModel):
    sale_id: int 
    customer_name: str
    product_name: str
    category_name: str
    quantity: int
    unit_price: float
    total_price: float


