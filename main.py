from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

app = FastAPI()

users = {}
orders = {}

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

@app.post("/users")
def create_user(payload: dict):
    user_id = payload["id"]
    users[user_id] = {
        "name": payload["name"],
        "email": payload["email"],
        "age": payload["age"],
    }
    return {"status": "created", "id": user_id}

@app.post("/orders")
def create_order(payload: dict):
    order_id = payload["order_id"]
    orders[order_id] = {
        "user_id": payload["user_id"],
        "amount": payload["amount"],
        "items": payload["items"],
    }
    return {"status": "created", "id": order_id}

@app.get("/users/{user_id}")
def get_user(user_id: str):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")
    return users[user_id]

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders[order_id]
