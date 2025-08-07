# Defining a Node class to represent each element in the linked list
class Node:
    def __init__(self, data):
        self.data = data #Stores a value
        self.next = None #pointer to next node,initially None

# Build linked list from list of numbers
def build_list(nums):
    head = None
    for num in reversed(nums):  # Insert at head to keep it simple
        new_node = Node(num)
        new_node.next = head
        head = new_node
    return head

# Print linked list
def print_list(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next
    print("None")

# Reverse linked list
def reverse_list(head):
    prev = None
    while head:
        next = head.next
        head.next = prev
        prev = head
        head = next
    return prev

# --- Main ---
nums = list(map(int, input("Enter numbers: ").split()))
head = build_list(nums)

print("Original:")
print_list(head)

head = reverse_list(head)

print("Reversed:")
print_list(head)
