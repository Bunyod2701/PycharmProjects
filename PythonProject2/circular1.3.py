# head <-> [1] <-> [2] <-> [3] <-> ... -> tail
# head <-> [1] <-> [3] <-> ... -> tail

def del(self):
    if self.head is None or self.head.next is None or self.head.next.next is None:
        return
    first=self.head
    second=first.next
    third=second.next

    first.next=third
    third.prev=first
