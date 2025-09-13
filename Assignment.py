row = int(input("Enter Row: "))
col = int(input("Enter Col: "))
print()
matrix = []

for x in range(row):
    print(f"Row number: {x+1}")
    tempRow = []
    for y in range(col):
        num = float(input("Enter number: "))
        tempRow.append(num)
    matrix.append(tempRow)

print()
target = float(input("Search: "))
print()
print("The numbers are:")

for r in matrix:
    print(" ".join(str(num)for num in r))
print()


found = []
for i, row in enumerate(matrix):
    for j, val in enumerate(row):
        if target == val:
            found.append(f"Row {i}, Col {j}")

if found:
    print(f"Number {target} is found at " + " and ".join(found))
else:
    print("Not found")