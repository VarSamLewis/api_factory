from fastapi import HTTPException
import sqlite3


def get_db_conn():
    conn = sqlite3.connect("../database/sales_data.db")
    conn.row_factory = sqlite3.Row
    return conn


def get_sale_for_product(product_name: str):
    conn = get_db_conn()
    cursor = conn.cursor()

    query = """
        SELECT 
            Sales.sale_id,
            Customers.customer_name,
            Products.product_name,
            Categories.category_name,
            Sales.quantity,
            Products.unit_price,
            Sales.quantity * Products.unit_price as total_price
        FROM Sales 
        INNER JOIN Products ON Sales.product_id = Products.product_id
        INNER JOIN Customers ON Sales.customer_id = Customers.customer_id
        INNER JOIN Categories ON Products.category_id = Categories.category_id
        WHERE Products.product_name = ?
    """

    try:
        cursor.execute(query, (product_name,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()
