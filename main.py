'''This module is the entrypoint for the `Cat's Rare Treasures` FastAPI app.'''

from fastapi import FastAPI, HTTPException
from db.models import fetch_all_shops, fetch_all_treasures

app =FastAPI()

# GET /api/shops 
@app.get("/api/shops")
def get_all_shops():
    response = fetch_all_shops()
    if not response:
        raise HTTPException(status_code=404, detail='No shops added yet.')
    return {"shops": response}

# GET /api/treasures
@app.get("/api/treasures")
def get_all_treasures():
    response = fetch_all_treasures()
    if not response:
        raise HTTPException(status_code=404, detail='No treasures added yet.')
    return {"treasures": response} 
