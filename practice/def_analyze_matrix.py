def analyze_matrix(matrix):
    # Check if the matrix is empty to avoid errors
    if not matrix or not matrix[0]:
        return {}

    # Initialize tracking variables using the very first element
    first_element = matrix[0][0]
    total_sum = 0
    largest = first_element
    smallest = first_element
    frequency = {}
    diagonal_sum = 0
    
    rows = len(matrix)
    cols = len(matrix[0])

    # Traversal using nested loops
    for i in range(rows):
        for j in range(cols):
            current = matrix[i][j]
            
            # 1️⃣ Total sum accumulation
            total_sum += current
            
            # 2️⃣ Find largest element
            if current > largest:
                largest = current
                
            # 3️⃣ Find smallest element
            if current < smallest:
                smallest = current
                
            # 4️⃣ Build frequency dictionary
            if current in frequency:
                frequency[current] += 1
            else:
                frequency[current] = 1
                
            # 6️⃣ Main diagonal sum (when row index matches column index)
            if i == j:
                diagonal_sum += current

    # 5️⃣ Find the most frequent number using the frequency dictionary
    most_frequent = None
    max_count = -1
    
    for num in frequency:
        if frequency[num] > max_count:
            max_count = frequency[num]
            most_frequent = num

    # Pack everything cleanly into a dictionary to return
    return {
        "total_sum": total_sum,
        "largest": largest,
        "smallest": smallest,
        "frequency": frequency,
        "most_frequent": most_frequent,
        "diagonal_sum": diagonal_sum
    }

# --- Testing the Function ---
matrix = [
    [1, 2, 3],
    [2, 5, 6],
    [7, 2, 9]
]
result = analyze_matrix(matrix)

# Displaying the results in the requested format
print(f"Total: {result['total_sum']}")
print(f"Largest: {result['largest']}")
print(f"Smallest: {result['smallest']}")
print("Frequency:")
for num, count in result['frequency'].items():
    print(f"  {num} → {count}")
print(f"Most frequent: {result['most_frequent']}")
print(f"Diagonal sum: {result['diagonal_sum']}")
