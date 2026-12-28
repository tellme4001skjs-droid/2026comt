count = 0
n = int(input())
k = int(input())
for i in range(1, n + 1, 1):
    if i % k == 0:
        count = count + 1
print(count)
