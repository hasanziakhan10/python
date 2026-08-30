# 1. Setup your initial variables
my_list = [1, 2, 3, 4, 5]
k = 10

# 2. Get the length of the list
n = 0
for item in my_list:
    n += 1

# Only run the rotation if the list is not empty
if n > 0:
    # Handle cases where k is larger than the list length
    k = k % n  

    # 3. Outer loop: Repeat the rotation process k times
    for _ in range(k):
        # Save the very last element
        last_element = my_list[n - 1]
        
        # Inner loop: Shift all elements one position to the right
        # We loop backwards from the last index down to index 1
        for i in range(n - 1, 0, -1):
            my_list[i] = my_list[i - 1]
            
        # Put the saved last element into the first spot (index 0)
        my_list[0] = last_element

# 4. Print the final result
print(my_list)  # Output: [4, 5, 1, 2, 3]
