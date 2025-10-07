"""
Binary Search - Iterative Implementation
Implements binary search algorithm using iterative (while loop) approach.
"""

try:
    N = int(input("Enter the number of items (up to 10): "))
    if N < 0:
        N = 0
    elif N > 10:
        N = 10
except ValueError:
    N = 0

numbers = []
for i in range(N):
    while True:
        try:
            num = float(input(f"Enter sorted number {i+1}: "))
            numbers.append(num)
            break
        except ValueError:
            print("Enter a number")

while True:
    try:
        target = float(input("Enter the target number: "))
        break
    except ValueError:
        print("Enter a number")

if N > 0 and not all(numbers[i] <= numbers[i+1] for i in range(len(numbers)-1)):
    print("Warning: Array is not sorted! Binary search may not work correctly.")

left, right = 0, N-1
found = False

if N == 0:
    print(-1)
    exit()

while left <= right:
    mid = (left + right) // 2
    if numbers[mid] == target:
        index = mid
        found = True 
        break
    elif numbers[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

print(index if found else -1)

