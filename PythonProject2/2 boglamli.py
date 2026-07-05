class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None   # 🔥 tail qo‘shildi

    def append(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
            self.tail = new   # 🔥 birinchi element
            return

        # 🔥 O(1) append (while yo‘q!)
        self.tail.next = new
        new.prev = self.tail
        self.tail = new

    # Toq elementlarni takrorlash
    def repeat_odd(self):
        p = self.head
        found = False

        while p:
            if p.data % 2 != 0:
                found = True

                new = Node(p.data)

                new.next = p.next
                new.prev = p

                if p.next:
                    p.next.prev = new
                else:
                    self.tail = new   # 🔥 oxirgi bo‘lsa tail yangilanadi

                p.next = new

                p = new.next   # skip duplicated node
            else:
                p = p.next

        if not found:
            print("Toq yo'q")
            return

        self.print_list()

    def print_list(self):
        p = self.head
        while p:
            print(p.data, end=" ")
            p = p.next
        print()

    def print_back(self):
        p = self.tail
        while p:
            print(p.data, end=" ")
            p = p.prev
        print()


# TEST
dll = DoublyLinkedList()

dll.append(-1)
dll.append(7)
dll.append(5)
dll.append(4)
dll.append(9)

print("Original:")
dll.print_list()

print("After repeat odd:")
dll.repeat_odd()

print("Backward:")
dll.print_back()


