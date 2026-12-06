# Task 6
items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]

items.remove("pen")
print(items)

popped = items.pop(2)
print(popped, items)

popped = items.pop()
print(popped, items)

del items[0]
print(items)

items.clear()
print(items, len(items))
