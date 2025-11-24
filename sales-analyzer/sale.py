# sales Data access and analysis
"""
1. CSV File reading
2. List
3. Dictionary
4. Tuple
5. While loop
"""

import csv

# Read csv + store in a list

sales_data = []

with open("sales.csv","r") as file:
    reader = csv.reader(file)
    next(reader) # header skip

    for row in reader:
        # convert each row in to a tuple (product,price,quantity)
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])

        sales_data.append((product,price,quantity))

print(sales_data) # list of tuples


# analyze sales using dictionary
sales_summary = {}


for item in sales_data:
    print(item)
    product,price,quantity = item
    total = price * quantity

    sales_summary[product] = total

print(sales_summary)

#Menu Using while loop

choice =0
while choice != 4:
    print("\n---  SALES ANALYSIS MENU ---")
    print("1. Show all sales records")
    print("2. Show total sales per product")
    print("3. show grand total sales")
    print("4. Exit")

    choice = int(input("Enter your choice"))

    if choice ==1:
        print("\n Sales Records (List of tuples)")
        for record in sales_data:
            print(record)

    elif choice ==2:
        print("\n Total sales per product)")
        for product,total in sales_summary.items():
            print(f"{product}: rs{total}")
    elif choice ==3:
        print("\n Grand Total sales)")
        grand_total = sum(sales_summary.values())
        print(f"grand total sales: rs{grand_total}")

    elif choice == 4:
        print("Exiting")

    else:
        print("Invalid choicec, try again")





