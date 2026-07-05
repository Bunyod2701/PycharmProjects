def swap(self):
    if (self.tail is None
        or self.tail.prev is None
        or self.tail.prev.prev is None):
        return

    last = self.tail
    second_last=self.tail.prev
    third_last=self.tail.prev.prev

    third_last.next=last
    last.prev=third_last
    last.next=second_last
    second_last.prev=last
    second_last.next=None
    self.tail=second_last

    # head <-> ... [n-2]<-> [n-1] <-> [n] -> tail
    # head <-> ... [n-2]<-> [n] <-> [n-1] -> tail