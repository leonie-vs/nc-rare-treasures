from db.connection import connect_to_db

# GET /api/shops model
def fetch_all_shops():
    connection = connect_to_db()
    try:
        query = """
                SELECT shop_id, shop_name, slogan
                FROM shops;
                """
        result = connection.run(query)
        cols = [c['name'] for c in connection.columns]
        formatted = [dict(zip(cols, shop)) for shop in result]
        return formatted
    finally:
        connection.close()

# GET /api/treasures
def fetch_all_treasures():
    connection = connect_to_db()
    try:
        query = """
                SELECT t.treasure_id, t.treasure_name, t.colour, t.age, t.cost_at_auction, shops.shop_name
                FROM treasures t
                JOIN shops ON t.shop_id = shops.shop_id
                ORDER BY t.age ASC;
                """
        result = connection.run(query)
        cols = [c['name'] for c in connection.columns]
        formatted = [dict(zip(cols, shop)) for shop in result]
        return formatted
    finally:
        connection.close()

print(fetch_all_treasures())

