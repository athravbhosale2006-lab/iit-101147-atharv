import csv

f = open("day01/Products.csv", "r")

data = csv.reader(f)
header = next(data)

products = []
for row in data:
    products.append(row)

f.close()

# print rows
for p in products:
    print(p[0], "-", p[1], "-", p[2], "-", p[3], "-", p[4])

# total rows
print("Total rows:", len(products))

# price > 500, average price, total quantity
above_500 = 0
total_price = 0
total_qty = 0

for p in products:
    price = float(p[3])
    qty = int(p[4])

    if price > 500:
        above_500 = above_500 + 1

    total_price = total_price + price
    total_qty = total_qty + qty

avg = total_price / len(products)

print("Products above 500:", above_500)
print("Average price:", avg)
print("Total quantity:", total_qty)

# search by category
cat = input("Enter category: ")
for p in products:
    if p[2].lower() == cat.lower():
        print(p[1])
