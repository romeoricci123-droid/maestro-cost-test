"""FastAPI microservice for user and order management."""
from fastapi import FastAPI

app = FastAPI()

users = {}
orders = {}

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
    return users[user_id]
