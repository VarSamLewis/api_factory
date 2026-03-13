from fastapi import FastAPI
from typing import List
from db_pull import get_sale_for_product
from models import SaleResponse

app = FastAPI()


@app.get("/sales", response_model=List[SaleResponse])
def get_product_by_name_endpoint(product_name: str):
    return get_sale_for_product(product_name)
