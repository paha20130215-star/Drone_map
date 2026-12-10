from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])

markers = []

@app.post("/add")
async def add(data: dict):
    markers.append(data)
    if len(markers) > 300:
        markers.pop(0)
    return {"ok": True}

@app.get("/markers")
async def get():
    return markers

@app.post("/clear")
async def clear():
    global markers
    markers = []
    return {"ok": True}

@app.post("/remove")
async def remove(data: dict):
    global markers
    # Эта часть удаляет точку, если название города совпадает
    markers = [m for m in markers if data['text'] not in m.get('text', '')]
    return {"ok": True}
