from myapp.data.db import get_connection

class DatabaseManager:
    @staticmethod
    def execute(query, params=(), fetch=False):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)

        result = cursor.fetchall() if fetch else None

        conn.commit()
        conn.close()
        return result
