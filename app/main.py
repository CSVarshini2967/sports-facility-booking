from fastapi import FastAPI
from app.database import engine, Base
import app.models
from app.routes import auth, sports, facilities, pricing_rules, bookings  # Import auth,sports router

app = FastAPI(title="Sports Facility Booking API")

@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)

# Include the auth router
app.include_router(auth.router)
app.include_router(sports.router)
app.include_router(facilities.router)
app.include_router(pricing_rules.router)
app.include_router(bookings.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Sports Facility Booking API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}