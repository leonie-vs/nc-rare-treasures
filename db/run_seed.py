'''This module contains the logic to seed the development databases
for the `Cat's Rare Treasures` FastAPI app.'''
from seed import seed_db
from db.connection import loaded_env

try:
    seed_db(loaded_env)
except Exception as e:
    print(e)
    raise e
