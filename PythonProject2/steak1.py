class Node:
    def __init__(self, phone, price):
        self.phone = phone
        self.price = price
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # enqueue (qo‘shish)
    def enqueue(self, phone, price):
        new_node = Node(phone, price)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    # dequeue (olib tashlash - birinchi element)
    def dequeue(self):
        if self.front is None:
            print("Navbat bo‘sh!")
            return None
        removed = (self.front.phone, self.front.price)
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return removed

    # navbatni ko‘rish
    def print_queue(self):
        temp = self.front
        if temp is None:
            print("Navbat bo‘sh")
            return
        while temp:
            print(f"Telefon: {temp.phone}, Narxi: {temp.price}")
            temp = temp.next


# ===== TEST =====

q = Queue()

# element qo‘shish
q.enqueue("iPhone 11", 500)
q.enqueue("Samsung A51", 300)
q.enqueue("Redmi Note 10", 250)

print("Navbat:")
q.print_queue()

# birinchi elementni olib tashlash
removed = q.dequeue()
print("\nO‘chirilgan:", removed)

print("\nYangi navbat:")
q.print_queue()