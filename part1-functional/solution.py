# Function to remove duplicates from a list while preserving order
# Approach: Make a single pass through the list whilst building a result list.
# If the element is not in the result list, add it, else it's a duplicate and ignore it. 
# This approach preserves the order of the original list and excludes any duplicates.
# Works even if the list is empty or contains all duplicates.
def remove_duplicates(list):
    result = []
    for item in list:
        if item not in result:
            result.append(item)

    return result


if __name__ == "__main__":
    print(remove_duplicates([1, 2, 3, 2, 4, 1, 5]))  # [1, 2, 3, 4, 5]
    print(remove_duplicates([1, 1, 1]))              # [1]
    print(remove_duplicates([]))                     # []
    