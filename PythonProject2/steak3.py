class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None  # P1
        self.rear = None   # P2

    # enqueue
    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    # dequeue
    def dequeue(self):
        if self.front is None:
            return None

        value = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return value

    # display
    def print_queue(self):
        temp = self.front
        if temp is None:
            print("Navbat bo‘sh")
            return
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()

    # asosiy shartli olib tashlash
    def remove_until_even(self):
        removed_values = []

        while self.front is not None:
            value = self.dequeue()
            removed_values.append(value)

            # juft son topilsa to'xtaymiz
            if value % 2 == 0:
                break

        print("\nOlib tashlangan elementlar:", removed_values)

        # yangi P1 va P2
        if self.front is None:
            print("Yangi P1 (front): None")
            print("Yangi P2 (rear): None")
        else:
            print("Yangi P1 (front):", self.front.data)
            print("Yangi P2 (rear):", self.rear.data)


# ===== TEST =====
q = Queue()

# navbatga element qo‘shish
q.enqueue(5)
q.enqueue(7)
q.enqueue(9)
q.enqueue(8)
q.enqueue(3)

print("Boshlang‘ich navbat:")
q.print_queue()

q.remove_until_even()

print("\nQolgan navbat:")
q.print_queue()