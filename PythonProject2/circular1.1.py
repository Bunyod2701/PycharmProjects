class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularList:
    def __init__(self):
        self.head = None

    # element qo‘shish (append)
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    def duplicate_first_positive(self):
        if self.head is None:
            return

        temp = self.head

        while True:
            if temp.data > 0:
                new_node = Node(temp.data)
                new_node.next = temp.next
                temp.next = new_node
                return

            temp = temp.next

            if temp == self.head:
                break

    # listni chiqarish
    def print_list(self):
        if self.head is None:
            print("Bo‘sh")
            return

        temp = self.head
        while True:
            print(temp.data, end=" -> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(head)")


# ===== TEST =====
cl = CircularList()

cl.append(-5)
cl.append(-2)
cl.append(-7)
cl.append(3)

print("Oldin:")
cl.print_list()

cl.duplicate_first_positive()

print("Keyin:")
cl.print_list()
