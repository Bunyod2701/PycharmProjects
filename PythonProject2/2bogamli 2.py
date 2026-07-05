class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None  # 🔥 tail qo‘shildi

    # Oxiriga qo‘shish
    def append(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            self.tail = new
            return

        self.tail.next = new
        new.prev = self.tail
        self.tail = new

    # Juft elementlarni o‘chirish
    def delete_even(self):
        p = self.head
        while p:
            nxt = p.next
            if p.data % 2 == 0:
                if p.prev:
                    p.prev.next = p.next
                else:
                    self.head = p.next

                if p.next:
                    p.next.prev = p.prev
                else:
                    self.tail = p.prev  # 🔥 oxirgi o‘chsa

            p = nxt

    # Oddiy chiqarish
    def print_list(self):
        p = self.head
        if not p:
            print("Ro'yxat bo'sh")
            return
        while p:
            print(p.data, end=" ")
            p = p.next
        print()

    # Teskari chiqarish (tail bilan)
    def print_reverse(self):
        p = self.tail
        if not p:
            print("Ro'yxat bo'sh")
            return
        while p:
            print(p.data, end=" ")
            p = p.prev
        print()


# 🔥 Test qilish
dll = DoublyLinkedList()

dll.append(2)
dll.append(1)
dll.append(4)
dll.append(9)
dll.append(-8)
dll.append(6)

print("Oddiy:")
dll.print_list()

dll.delete_even()

print("Juftlar o‘chdi:")
dll.print_list()

print("Teskari (keyin):")
dll.print_reverse()