# logical operators are and or not
fuel = int(input())
temp = int(input())
if  fuel >= 80 and not(fuel==99) and (temp < 40 or temp == 50) :
    print("move ")
else:
    print("stop")

price = int(input())
bag_weight = int(input())
if not(bag_weight == 13) and(bag_weight < 20) and(price >= 5000 or price%100 == 0) :
    print(" open")
else:
    print(" closed")