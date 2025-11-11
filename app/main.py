from fastapi import FastAPI
from routers import users
from models.users import * # Import models
from database import engine

app = FastAPI()

# Create tables (for dev; use migrations in prod)
Base.metadata.create_all(bind=engine)

app.include_router(users.router)

