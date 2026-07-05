class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularList:
    def __init__(self):
        self.head = None

    # element qo‘shish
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

    # birinchi toq elementni o‘chirish
    def delete_first_odd(self):
        if self.head is None:
            return

        curr = self.head
        prev = None

        while True:
            if curr.data % 2 != 0:
                if curr == self.head:
                    temp = self.head
                    while temp.next != self.head:
                        temp = temp.next

                    # head ni o‘zgartirish
                    if self.head.next == self.head:
                        self.head = None
                    else:
                        self.head = self.head.next
                        temp.next = self.head

                else:
                    prev.next = curr.next

                return

            prev = curr
            curr = curr.next

            if curr == self.head:
                break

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
cl = CircularList()

cl.append(6)
cl.append(4)
cl.append(8)
cl.append(9)


print("Oldin:")
cl.print_list()

cl.delete_first_odd()

print("Keyin:")
cl.print_list()