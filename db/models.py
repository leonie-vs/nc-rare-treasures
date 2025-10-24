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
        formatted_shops = [dict(zip(cols, shop)) for shop in result]
        return formatted_shops
    finally:
        connection.close()