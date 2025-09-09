from fastapi import FastAPI
from src.routes.file import router

app = FastAPI(title="Invoice Reader", version="1.0.0")

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI + Poetry!"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)
