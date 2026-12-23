from fastapi import FastAPI, Depends

app = FastAPI()

# Dependency function
def get_username():
    return "Asim"

# Inject dependency into endpoint
@app.get("/profile")
def get_profile(username: str = Depends(get_username)):
    return {
        "message": "Welcome!",
        "username": username
    }