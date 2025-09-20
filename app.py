from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from repo.database import engine, Base
from routes import include_routers
from config.settings import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:5500",
    'http://localhost:5173',
    "https://110ec28e5bac.ngrok-free.app"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

include_routers(app)

@app.get("/")
def read_root():
    return {"message": "ok"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn, os
    kwargs = dict(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )
    uvicorn.run("app:app", **kwargs, reload=True)