from DataBase import get_connection


def delete_product():

    print("\n" + "=" * 50)
    print("              DELETE PRODUCT")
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
        print("\nProduct Details:")
        print("Product :", product[1])
        print("Category:", product[2])
        print("Price   :", product[3])
        print("Stock   :", product[4])

        confirm = input("\nAre you sure you want to delete this product? (yes/no): ")

        if confirm.lower() == "yes":

            cursor.execute(
                "DELETE FROM products WHERE product_id = %s",
                (product_id,)
            )

            conn.commit()

            print("\nProduct deleted successfully!")

        else:
            print("\nDelete cancelled!")

    cursor.close()
    conn.close()


delete_product()