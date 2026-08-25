from DataBase import get_connection


def show_products():

    print("Connecting to database...")

    conn = get_connection()

    print("Database connected successfully!")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    print("\n" + "=" * 70)
    print("                    PRODUCT LIST")
    print("=" * 70)

    print(
        f"{'ID':<5}"
        f"{'PRODUCT':<25}"
        f"{'CATEGORY':<20}"
        f"{'PRICE':<10}"
        f"{'STOCK':<10}"
    )

    print("-" * 70)

    for product in products:
        print(
            f"{product[0]:<5}"
            f"{product[1]:<25}"
            f"{product[2]:<20}"
            f"{product[3]:<10}"
            f"{product[4]:<10}"
        )

    print("=" * 70)

    cursor.close()
    conn.close()


show_products()