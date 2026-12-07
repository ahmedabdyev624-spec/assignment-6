def sum_range(a, b):
    total = 0
    for i in range(a, b + 1):
        if i % 2 == 0:
            total += i
    return total

a, b = map(int, input().split())
print(sum_range(a, b))