monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
] 
suma = 0 
for row in monthly_expenses:
    for znak in row:
        suma += znak

# Print expenses
print('MONTHLY EXPENSES')
print(suma)
