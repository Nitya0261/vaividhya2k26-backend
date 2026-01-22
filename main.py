from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import events, registrations, admin
from database import events_collection

app = FastAPI(title="Vividhya Backend API")

app.include_router(events.router)
app.include_router(registrations.router)
app.include_router(admin.router)
@app.get("/db-test")
async def db_test():
    await events_collection.find_one()
    return {"db": "connected"}

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Vaividhya Event Registration API",
    version="1.0.0"
)



# ------------------ Routes ------------------
app.include_router(registrations.router, prefix="/api", tags=["Registration"])
app.include_router(events.router, prefix="/api", tags=["Events"])
app.include_router(admin.router, prefix="/api", tags=["Admin"])

# ------------------ Health Check ------------------
@app.get("/")
def root():
    return {"status": "Vaividhya backend is running 🚀"}

# ------------------ CORS (React frontend) ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # change to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Backend deployed successfully 🚀"}