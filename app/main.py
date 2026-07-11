from fastapi import FastAPI
from app.database import engine, Base
import app.models
from app.routes import auth, sports, facilities, pricing_rules, bookings, users  # Import auth,sports router
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi.responses import HTMLResponse

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
        }
    )

@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)

# Include the auth router
app.include_router(auth.router)
app.include_router(sports.router)
app.include_router(facilities.router)
app.include_router(pricing_rules.router)
app.include_router(bookings.router)
app.include_router(users.router)



@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(
        "auth/login.html",
        {"request": request}
    )


@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse(
        "auth/register.html",
        {"request": request}
    )
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    return templates.TemplateResponse(
        "dashboard/dashboard.html",
        {"request": request}
    )
@app.get("/sports-page", response_class=HTMLResponse)
def sports_page(request: Request):
    return templates.TemplateResponse(
        "sports/sports.html",
        {"request": request}
    )
@app.get("/facilities-page", response_class=HTMLResponse)
def facilities_page(request: Request):
    return templates.TemplateResponse(
        "facilities/facilities.html",
        {
            "request": request
        }
    )
@app.get("/booking-page", response_class=HTMLResponse)
def booking_page(request: Request):
    return templates.TemplateResponse(
        "booking/booking.html",
        {"request": request}
    )

@app.get("/bookings-page", response_class=HTMLResponse)
def my_bookings_page(request: Request):
    return templates.TemplateResponse(
        "booking/my_bookings.html",
        {"request": request}
    )
@app.get("/admin/dashboard", response_class=HTMLResponse)
def admin_dashboard(request: Request):
    return templates.TemplateResponse(
        "admin/dashboard.html",
        {"request": request}
    )
@app.get("/admin/sports", response_class=HTMLResponse)
def admin_sports_page(request: Request):
    return templates.TemplateResponse(
        "admin/manage_sports.html",
        {"request": request}
    )
@app.get("/admin/facilities", response_class=HTMLResponse)
def manage_facilities_page(request: Request):
    return templates.TemplateResponse(
        "admin/manage_facilities.html",
        {"request": request}
    )
@app.get("/admin/bookings", response_class=HTMLResponse)
def admin_bookings_page(request: Request):

    return templates.TemplateResponse(
        "admin/bookings.html",
        {
            "request": request
        }
    )
@app.get("/admin/users", response_class=HTMLResponse)
def users_page(request: Request):

    return templates.TemplateResponse(
        "admin/users.html",
        {
            "request": request
        }
    )
@app.get("/admin/pricing", response_class=HTMLResponse)
def pricing_page(request: Request):

    return templates.TemplateResponse(
        "admin/pricing.html",
        {"request": request}
    )