# order_service/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI(title="Order Service", version="0.1.0")

# ✅ Base URL without trailing slash
PRODUCT_SERVICE_URL = "http://product-service:8000"

# ---------- Schemas ----------
class OrderCreate(BaseModel):
    product_id: int
    quantity: int

class OrderOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    total_price: float
    status: str

# ---------- Fake DB ----------
orders_db = []
order_id_counter = 1

# ---------- Endpoints ----------
@app.post("/orders/", response_model=OrderOut)
def create_order(order: OrderCreate):
    global order_id_counter

    # ✅ Correct URL (no double slash)
    url = f"{PRODUCT_SERVICE_URL}/products/{order.product_id}"

    try:
        response = requests.get(url)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error contacting product service: {str(e)}")

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail=f"Error contacting product service: {response.status_code}: {response.text}")

    product = response.json()

    # Calculate total price
    total_price = product["price"] * order.quantity

    # Fake save in DB
    new_order = {
        "id": order_id_counter,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "total_price": total_price,
        "status": "confirmed",
    }
    orders_db.append(new_order)
    order_id_counter += 1

    return new_order


@app.get("/orders/", response_model=list[OrderOut])
def list_orders():
    return orders_db


@app.get("/orders/{order_id}", response_model=OrderOut)
def get_order(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")
