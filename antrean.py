"""Queue berbasis linked list."""
from node import Node


class Queue:
    """Queue berbasis linked list: enqueue dan dequeue O(1)."""
    def __init__(self):
        self.depan = self.belakang = None
        self.ukuran = 0

    def enqueue(self, item):
        node = Node(None, item)
        if self.belakang:
            self.belakang.next = node
        else:
            self.depan = node
        self.belakang = node
        self.ukuran += 1

    def dequeue(self):
        if not self.depan:
            return None
        node = self.depan
        self.depan = node.next
        if not self.depan:
            self.belakang = None
        self.ukuran -= 1
        return node.value

    def kosong(self):
        return self.ukuran == 0
