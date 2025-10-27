'''This module contains the test suite for the
`Cat's Rare Treasures` FastAPI app.'''

import pytest
from fastapi.testclient import TestClient
from db.seed import seed_db
from main import app
 
@pytest.fixture(autouse=True)
def reset_db():
    seed_db('test')

# Test 1
class TestShops:
    def test_get_all_shops(self):
        test_client = TestClient(app).get("/api/shops")
        shops = test_client.json().get("shops", None)
        assert test_client.status_code == 200
        assert shops
        assert len(shops) == 11
        for shop in shops:
            assert isinstance(shop["shop_id"],int)
            assert isinstance(shop["shop_name"],str)
            assert isinstance(shop["slogan"],str)

# Test 2
class TestTreasures:
    def test_get_all_treasures(self):
        test_client = TestClient(app).get("/api/treasures")
        treasures = test_client.json().get("treasures", None)
        print(treasures)
        assert test_client.status_code == 200
        assert treasures
        assert len(treasures) == 26
        for treasure in treasures:
            assert isinstance(treasure["treasure_id"],int)
            assert isinstance(treasure["treasure_name"],str)
            assert isinstance(treasure["colour"],str)
            assert isinstance(treasure["age"],int)
            assert isinstance(treasure["cost_at_auction"],float)
            assert isinstance(treasure["shop_name"],str)
        assert treasures[0]["age"] <= treasures[1]["age"] <= treasures[2]["age"]
     
