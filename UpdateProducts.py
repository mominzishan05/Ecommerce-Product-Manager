from DataBase import get_connection


def update_product():

    print("\n" + "=" * 50)
    print("              UPDATE PRODUCT")
    print("=" * 50)

    product_id = int(input("Enter Product ID: "))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM products WHERE product_id = %s",
        (product_id,)
    )

    product = cursor.fetchone()

    if product is None:
        print("\nProduct not found!")

    else:
        print("\nCurrent Product Details:")
        print("Product :", product[1])
        print("Category:", product[2])
        print("Price   :", product[3])
        print("Stock   :", product[4])

        new_price = float(input("\nEnter new price: "))
        new_stock = int(input("Enter new stock: "))

        cursor.execute(
            """
            UPDATE products
            SET price = %s, stock = %s
            WHERE product_id = %s
            """,
            (new_price, new_stock, product_id)
        )

        conn.commit()

        print("\nProduct updated successfully!")

    cursor.close()
    conn.close()


update_product()