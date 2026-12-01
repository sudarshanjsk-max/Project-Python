n = int(input())
total = 0

for num in range(1, n + 1,2):
    if not  num%2== 0 :
        total += num
print(total)
