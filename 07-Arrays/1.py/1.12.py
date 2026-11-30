categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]
max = max(expenses)
for i in range(len(expenses)):
    if max==expenses[i]:
        print(f"najdrosza kategoria to {categories[i]}")