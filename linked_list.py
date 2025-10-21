class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    """
    Linked List implementation with basic operations.
    The list will be 0-indexed.
    """

    # Check if the list is empty
    def is_empty(self):
        return self.head is None

    # Append node to the end of the list
    def append(self, data):
        new_node = Node(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    # Prepend node to the beginning of the list
    def prepend(self, data):
        new_node = Node(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self.size += 1

    # Insert node at a specific index
    def insert(self, index, data):
        if index < 0 or index > self.size:
            raise IndexError("Index out of bounds")

        if index == 0:
            self.prepend(data)
            return

        if index == self.size:
            self.append(data)
            return

        new_node = Node(data)
        current = self.head
        for _ in range(index - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self.size += 1

    # Delete node at a specific index
    def delete(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")

        if index == 0:
            deleted_node = self.head
            self.head = self.head.next

            if self.size == 1:
                self.tail = None
        else:
            current = self.head
            for _ in range(index - 1):
                current = current.next

            deleted_node = current.next
            current.next = deleted_node.next
            if index == self.size - 1:
                self.tail = current

        self.size -= 1
        return deleted_node.data

    # Get data at a specific index
    def get_at_index(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")

        current = self.head
        for _ in range(index):
            current = current.next

        return current.data

    # Display the linked list
    def display(self):
        head = self.head
        while head:
            print(head.data)
            head = head.next
