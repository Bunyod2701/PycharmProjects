class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    # pop
    def pop(self):
        if self.top is None:
            print("Stek bo‘sh!")
            return None
        removed = self.top.data
        self.top = self.top.next
        return removed

    # chop etish
    def print_stack(self):
        temp = self.top
        if temp is None:
            print("Stek bo‘sh")
            return
        while temp:
            print(temp.data)
            temp = temp.next

    # minimal uzunlikdagi satrni topish
    def min_length_string(self):
        temp = self.top
        if temp is None:
            return None

        min_str = temp.data
        while temp:
            if len(temp.data) < len(min_str):
                min_str = temp.data
            temp = temp.next
        return min_str


# ====== TEST ======
stack = Stack()

# element qo‘shish
stack.push("sf")
stack.push("246745")
stack.push("ssd4")
stack.push("salom")

print("Stek tarkibi:")
stack.print_stack()

# 2 ta elementni olib tashlash
stack.pop()
stack.pop()

print("\n2 ta element o‘chirilgandan keyin:")
stack.print_stack()

# minimal uzunlikdagi satr
print("\nMinimal uzunlikdagi satr:", stack.min_length_string())