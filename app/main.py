import logfire
from fastapi import FastAPI
from app.orders.interface.api.v1.router import api_router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
app.include_router(api_router)

logfire.configure()
logfire.instrument_fastapi(app)
