# Python program to find the row with the most number of 1s in a binary matrix
def FindOne(n, m, arr):
    max_count = -1
    row_index = -1

    for i in range(n):
        # Count how many 1s are in the current row
        current_count = arr[i].count(1)
        
        # Track the row with the highest count
        if current_count > max_count:
            max_count = current_count
            row_index = i
            
    print(f"Row with most 1s is: {row_index} (Count: {max_count})")

# Input dimensions
n, m = map(int, input("Enter n and m: ").split())

# Input the matrix row by row
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

FindOne(n, m, matrix)
