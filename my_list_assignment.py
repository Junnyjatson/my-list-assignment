# my_list_assignment.py
# Step-by-step solution for the list assignment with clear prints.

def main():
    # 1. Create an empty list called my_list.
    my_list = []
    print("Step 1 — start:", my_list)

    # 2. Append the following elements to my_list: 10, 20, 30, 40.
    my_list.append(10)
    my_list.append(20)
    my_list.append(30)
    my_list.append(40)
    print("Step 2 — after appends:", my_list)

    # 3. Insert the value 15 at the second position (index 1).
    my_list.insert(1, 15)
    print("Step 3 — after insert 15 at index 1:", my_list)

    # 4. Extend my_list with another list: [50, 60, 70].
    my_list.extend([50, 60, 70])
    print("Step 4 — after extend [50, 60, 70]:", my_list)

    # 5. Remove the last element from my_list.
    removed = my_list.pop()
    print(f"Step 5 — after pop last (removed {removed}):", my_list)

    # 6. Sort my_list in ascending order.
    my_list.sort()
    print("Step 6 — after sort ascending:", my_list)

    # 7. Find and print the index of the value 30 in my_list.
    index_30 = my_list.index(30)
    print("Step 7 — index of 30 is:", index_30)

if __name__ == "__main__":
    main()
