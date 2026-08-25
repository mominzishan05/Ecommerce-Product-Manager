import mysql.connector


def get_connection():

    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="prime9900",
        database="ecommerce_db",
        use_pure=True
    )

    return conn