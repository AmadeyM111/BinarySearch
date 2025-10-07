"""
Binary Search - Recursive Implementation
Implements binary search algorithm using recursive approach.
"""

def binary_search(numbers, target, left, right):
    """
    Recursive binary search function.
    
    Args:
        numbers: sorted array of numbers
        target: number to find
        left: left boundary index
        right: right boundary index
    
    Returns:
        index of target if found, -1 otherwise
    """
    if left > right:
        return -1
    mid = (left + right) // 2
    if numbers[mid] == target:
        return mid
    elif numbers[mid] < target:
        return binary_search(numbers, target, mid + 1, right)
    else:
        return binary_search(numbers, target, left, mid - 1)

try:
    N = int(input("Enter the number of size of array (up to 10): "))
    if N < 0:
        N = 0
    if N > 10:
        N = 10
except ValueError:
    print("Invalid input! Setting N to 0.")
    N = 0

if N == 0:
    print("No numbers to search through!")
    exit()

numbers = []
for i in range(N):
    while True:
        try:
            num = float(input(f"Enter sorted number {i+1}: "))
            numbers.append(num)
            break
        except ValueError:
            print("Enter a number!")

if N > 0 and not all(numbers[i] <= numbers[i+1] for i in range(len(numbers)-1)):
    print("Warning: Array is not sorted! Binary search may not work correctly.")

while True:
    try: 
        target = float(input("Enter the target number: "))
        break
    except ValueError:
        print("Enter a number!")

index = binary_search(numbers, target, 0, N - 1)
if index == -1:
    print("Target not found in array!")
else:
    print(f"Target found at index {index}.")

