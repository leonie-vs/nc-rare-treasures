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
