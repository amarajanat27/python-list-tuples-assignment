# Task 13
prices = (250, 400, 150)

# prices[0] = 300
# Error: TypeError: 'tuple' object does not support item assignment

# Step 2: Convert tuple into list
price_list = list(prices)
price_list[0] = 300
prices = tuple(price_list)

print(prices)

# Step 3: Add 500
prices += (500,)

print(prices)

# Step 4: Remove 400
price_list = list(prices)
price_list.remove(400)
prices = tuple(price_list)

print(prices)
