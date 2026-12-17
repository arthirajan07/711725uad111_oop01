class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new = Node(value)

        if self.head is None:
            self.head = new
            return

        node = self.head
        while node.next is not None:
            node = node.next

        node.next = new

    def __len__(self):
        count = 0
        node = self.head

        while node is not None:
            count += 1
            node = node.next

        return count

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __repr__(self):
        if self.head is None:
            return "empty"
        return " -> ".join(str(value) for value in self)


lst = LinkedList()
print(repr(lst))

lst.append(1)
lst.append(2)
lst.append(3)

print(repr(lst))
print(len(lst), 2 in lst, 5 in lst)

numbers = LinkedList()
numbers.append(10)
numbers.append(20)
numbers.append(30)

print(list(numbers))