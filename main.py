from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello World from FastAPI!"}


@app.get("/health")
def health():
    return {"status": "healthy"}
