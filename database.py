import psycopg2


def connect():
    return psycopg2.connect(
        database="price_db",
        user="postgres",
        password="114477",
        host="localhost",
        port="5432"
    )
 print("connnection success")
def insert_data(name, price):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO prices (product_name, price) VALUES (%s, %s)",
        (name, price)
    )

    conn.commit()
    conn.close()


def get_last_price(name):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "SELECT price FROM prices WHERE product_name=%s ORDER BY created_at DESC LIMIT 1",
        (name,)
    )

    result = cur.fetchone()
    conn.close()
 
    return result[0] if result else None
