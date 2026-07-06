from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

users = {}
orders = {}

class UserCreate(BaseModel):
    id: str
    name: str
    email: str
    age: int

class OrderCreate(BaseModel):
    order_id: str
    user_id: str
    amount: float
    items: List[str]

@app.post("/users")
def create_user(payload: UserCreate):
    users[payload.id] = {
        "name": payload.name,
        "email": payload.email,
        "age": payload.age,
    }
    return {"status": "created", "id": payload.id}

@app.post("/orders")
def create_order(payload: OrderCreate):
    orders[payload.order_id] = {
        "user_id": payload.user_id,
        "amount": payload.amount,
        "items": payload.items,
    }
    return {"status": "created", "id": payload.order_id}

@app.get("/users/{user_id}")
def get_user(user_id: str):
    return users[user_id]
