from fastapi import FastAPI

app = FastAPI(
    title="AI Knowledge Assistant",
    description="A simple AI knowledge assistant",
    version="0.1.0"
)

users = [
    {
        "id": 1,
        "name": "Alice",
        "email": "alice@example.com",
        "age": 25,
        "role": "admin",
    },
    {
        "id": 2,
        "name": "Bob",
        "email": "bob@example.com",
        "age": 30,
        "role": "user",
    },
]

@app.get("/")
def home():
    return {"message": "Welcome to AI Knowledge Assistant"}

@app.get("/users")
def get_users(): 
    return users