from fastapi import FastAPI, HTTPException, status

app = FastAPI()

order_list = [
    {
        "order_id": 101,
        "customer": "Aarav Sharma",
        "items": ["Wireless Mouse", "USB-C Cable"],
        "total_amount": 1499.00,
        "status": "Delivered"
    },
    {
        "order_id": 102,
        "customer": "Priya Patel",
        "items": ["Mechanical Keyboard"],
        "total_amount": 4500.00,
        "status": "Shipped"
    },
    {
        "order_id": 103,
        "customer": "Rohan Verma",
        "items": ["Laptop Stand", "Webcam"],
        "total_amount": 3250.00,
        "status": "Pending"
    }
]


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/orders")
async def get_orders():
    return order_list

@app.get("/orders/{order_id}")
async def get_order_by_id(order_id:int):
    for order in order_list:
        if order["order_id"] == order_id:
            return order
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Order {order_id} not found",
        )