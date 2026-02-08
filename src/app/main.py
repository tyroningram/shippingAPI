from typing import Any
from fastapi import FastAPI

app = FastAPI()

shippments = {
    26000: {"destination": "New York", "status": "in transit", "estimated_delivery": "2024-07-01", "weight": 5, "contents": "Books"},
    26001: {"destination": "Los Angeles", "status": "delivered", "estimated_delivery": "2024-06-25", "weight": 10, "contents": "Electronics"},
    26002: {"destination": "Chicago", "status": "pending", "estimated_delivery": "2024-07-05", "weight": 3, "contents": "Clothing"},
}


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/shipment")
async def get_shipment(id: int | None = None) -> dict[str, Any]:
    if id is not None and id in shippments:
        return {"shipment_id": id, **shippments[id]}
    else:
        return {"error": "Shipment not found"}
    


@app.post("/shipment")
async def create_shipment(destination: str) -> dict[str, Any]:
    new_id = max(shippments.keys()) + 1
    shippments[new_id] = {"destination": destination, "status": "pending", "estimated_delivery": "2024-07-10", "weight": 0, "contents": ""}
    return {"shipment_id": new_id, **shippments[new_id]}
