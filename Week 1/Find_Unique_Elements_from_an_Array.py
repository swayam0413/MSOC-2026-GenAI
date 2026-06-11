def get_unique_elements(arr):
    unique = []

    for item in arr:
        if item not in unique:
            unique.append(item)

    return unique


# Input array using a loop
n = int(input("Enter the number of elements: "))

arr = []
for i in range(n):
    element = int(input(f"Enter element {i + 1}: "))
    arr.append(element)

# Get unique elements
unique_elements = get_unique_elements(arr)

# Display result
print("Original Array:", arr)
print("Unique Elements:", unique_elements)