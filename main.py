from fastapi import FastAPI

app = FastAPI(
    title="Git & FastAPI Learning Lab",
    description="A simple project baseline to learn Git, GitHub, and FastAPI basics.",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the FastAPI Learning Lab!",
        "status": "Running smoothly",
        "tutorial_tip": "Next, let's learn how Git tracks changes in this repository!"
    }

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {
        "item_id": item_id,
        "query_param": q,
        "description": f"You requested item {item_id}"
    }

@app.get("/about")
def read_about():
    return {
        "title": "About this Lab",
        "purpose": "Learning FastAPI and Git branching",
        "status": "Feature branch successfully created and modified!"
    }

@app.get("/contact")
def read_contact():
    return {
        "email": "support@example.com",
        "github": "https://github.com/mandaratcode",
        "message": "Feel free to reach out with any questions!"
    }

@app.get("/users/{username}")
def read_user(username: str):
    return {
        "username": username,
        "is_premium": False,
        "greeting": f"Hello, {username}! Welcome back to the Learning Lab!"
    }
