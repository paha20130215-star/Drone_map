from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])

markers = []

@app.post("/add")
async def add(data: dict):
    markers.append(data)
    if len(markers) > 200:
        markers.pop(0)
    return {"ok": True}

@app.get("/markers")
async def get():
    return markers
