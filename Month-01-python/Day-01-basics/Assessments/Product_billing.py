print("     *****Product Billing*****")
print("        -------------------")

product_name_1 = input("Enter the product name: ")
quantity_1 = int(input("Enter the quantity: "))
unit_price_1 = float(input("Enter the unit price: "))
total_price_1 = quantity_1 * unit_price_1   

product_name_2 = input("Enter the product name: ")
quantity_2 = int(input("Enter the quantity: "))
unit_price_2 = float(input("Enter the unit price: "))
total_price_2 = quantity_2 * unit_price_2

product_name_3 = input("Enter the product name: ")
quantity_3 = int(input("Enter the quantity: "))
unit_price_3 = float(input("Enter the unit price: "))
total_price_3 = quantity_3 * unit_price_3   
print()
print()
print("Product Name:", product_name_1)
print("Quantity:", quantity_1)
print("Unit Price:", unit_price_1)
print("Total Price:", total_price_1)
print()
print("Product Name:", product_name_2)
print("Quantity:", quantity_2)
print("Unit Price:", unit_price_2)
print("Total Price:", total_price_2)
print()
print("Product Name:", product_name_3)
print("Quantity:", quantity_3)
print("Unit Price:", unit_price_3)
print("Total Price:", total_price_3)
print()
print("Grand Total:", total_price_1 + total_price_2 + total_price_3)

