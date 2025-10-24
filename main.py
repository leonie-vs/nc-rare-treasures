'''This module is the entrypoint for the `Cat's Rare Treasures` FastAPI app.'''

from fastapi import FastAPI
from db.models import fetch_all_shops

app =FastAPI()

# GET /api/shops 
@app.get("/api/shops")
def get_all_shops():
    response = fetch_all_shops()
    return {"shops": response}