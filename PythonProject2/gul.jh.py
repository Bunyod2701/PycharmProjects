def first_and_fifth(self):
    if (self.head is None
            or self.head.next is None
            or self.head.next.next is None
            or self.head.next.next.next is None
            or self.head.next.next.next.next is None):

        return

    first = self.head
    second=first.next
    third=second.next
    fourth=third.next
    fifth=fourth.next

    copy1=Node(first.data)
    copy1.next=first.next
    first.next=copy1
    copy2=Node(second.data)
    copy2.next=second.next
    second.next=copy2

    # head -> [1] -> [2] -> [3] -> ... -> None
    # head -> [1] -> [1'] -> [2] -> [2'] -> [3] -> ... -> None