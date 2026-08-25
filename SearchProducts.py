from DataBase import get_connection


def search_product():

    print("\n" + "=" * 50)
    print("              SEARCH PRODUCT")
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

        print("\n" + "=" * 50)
        print("            PRODUCT DETAILS")
        print("=" * 50)

        print("ID       :", product[0])
        print("Product  :", product[1])
        print("Category :", product[2])
        print("Price    :", product[3])
        print("Stock    :", product[4])

        print("=" * 50)

    cursor.close()
    conn.close()


search_product()