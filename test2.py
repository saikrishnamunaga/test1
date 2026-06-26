def performOperations(arr, operations):
    for left, right in operations:
        arr[left:right + 1] = arr[left:right + 1][::-1]
    return arr

n = int(input())
arr = list(map(int, input().split()))

q = int(input())

operations = []
for _ in range(q):
    left, right = map(int, input().split())
    operations.append([left, right])

result = performOperations(arr, operations)
print(result)