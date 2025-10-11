from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()
visits = {} 

origins = [
    "http://localhost:4321",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VisitData(BaseModel):
    visits: str  # Ejemplo: "/blog/mi-post"

@app.post("/visit")
def visit(data: VisitData):
    global visits
    pathname = data.visits

    # ✅ Si el pathname ya existe, incrementa; si no, empieza en 1
    visits[pathname] = visits.get(pathname, 0) + 1

    return {
        "message": "Visit recorded",
        "path": pathname,
        "count": visits[pathname],
    }

@app.get("/get-visits")
def get_visit():
    global visits
    return {"visits": visits}
