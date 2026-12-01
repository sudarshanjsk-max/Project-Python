rows=int(input())
columns=int(input())
symbol=input()
for x in range(rows):
    for y in range(columns):
        print(symbol, end="")
    print()
# print a square
sides = int(input())
for x in range(sides):
    for y in range(sides):
        print(symbol, end="")
        print()