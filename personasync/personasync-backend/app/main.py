from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import auth, personality, skills, availability, match

app = FastAPI(title="PersonaSync API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(personality.router)
app.include_router(skills.router)
app.include_router(availability.router)
app.include_router(match.router)

@app.get("/")
def root():
    return {"message": "PersonaSync API running"}
