from DataBase import get_connection


def add_product():

    print("\n" + "=" * 50)
    print("                ADD PRODUCT")
    print("=" * 50)

    product = input("Enter product name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock: "))

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO products
        (product_name, category, price, stock)
        VALUES (%s, %s, %s, %s)
    """

    values = (product, category, price, stock)

    cursor.execute(query, values)

    conn.commit()

    print("\nProduct added successfully!")

    cursor.close()
    conn.close()


add_product()