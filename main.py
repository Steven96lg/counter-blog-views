from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
visits = 0

origins = [
    "http://localhost:4321",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
     allow_credentials=True,  # Si usas cookies o auth
    allow_methods=["*"],  # Permite todos los métodos: GET, POST, PUT, DELETE...
    allow_headers=["*"],  # Permite todos los headers (Content-Type, Authorization, etc.)
)

@app.get("/visit")
def visit():
    global visits
    visits += 1
    return {"visits": visits}