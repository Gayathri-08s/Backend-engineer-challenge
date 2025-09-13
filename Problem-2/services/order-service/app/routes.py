from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, database
import requests

router = APIRouter()

# ✅ Correct internal service URL (product-service:8001, not 8000)
PRODUCT_SERVICE_URL = "http://product-service:8000/products"

@router.post("/", response_model=schemas.OrderOut)
def create_order(order: schemas.OrderCreate, db: Session = Depends(database.get_db)):
    product_url = f"{PRODUCT_SERVICE_URL}/{order.product_id}"

    try:
        resp = requests.get(product_url, timeout=5)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Error contacting product service: {str(e)}")

    if resp.status_code != 200:
        raise HTTPException(
            status_code=resp.status_code,
            detail=f"{resp.status_code}: {resp.text}"
        )

    product = resp.json()

    # ✅ Remove stock check (since product-service doesn’t provide it yet)
    # If you want to keep it, add stock to product-service schema
    if "price" not in product:
        raise HTTPException(status_code=500, detail="Product data missing price field")

    total_price = product["price"] * order.quantity

    db_order = models.Order(
        product_id=order.product_id,
        quantity=order.quantity,
        total_price=total_price,
        status="PENDING"
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    return db_order
