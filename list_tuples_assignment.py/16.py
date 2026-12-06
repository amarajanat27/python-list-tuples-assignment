# Task 16
stock = ["rice", "sugar", "flour"]
rates = (180, 160, 120)

# Step 1
stock.append("oil")
rates += (550,)

print(stock, rates, len(stock) == len(rates))

# Step 2: Sort a list copy of rates
rate_list = list(rates)
rate_list.sort()

print(rate_list[-1], rate_list[0])

# Step 3: Sort a copy of stock
stock_copy = stock.copy()
stock_copy.sort()

print(stock_copy, stock)
