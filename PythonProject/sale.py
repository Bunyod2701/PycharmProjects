class Tugun:
    def __init__(self,data):
        self.data = data
        self.next=None

class A_list:
    def __init__(self):
        self.head=None

    def tugun_qoshish(self,data):
        newnode=Tugun(data)
        if self.head==None:
            self.head=newnode

            return

        x=self.head
        while x.next!=None:
            x=x.next

        x.next=newnode

    def chop(self):
        p=self.head
        while p!=None:
            print(p.data)

            p=p.next

    def musbat(self):
        p = self.head

        while p is not None:
            if p.data > 0:
                print(p.data)
                print(p.data)
                return
            p = p.next

        print("Musbat son topilmadi")

l=A_list()
l.tugun_qoshish(2)
l.tugun_qoshish(-3)
l.tugun_qoshish(-4)
l.tugun_qoshish(5)
l.chop()



