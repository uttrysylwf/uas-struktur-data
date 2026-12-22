"""Simpul linked list."""

class Node:
    """Simpul linked list untuk separate chaining."""
    def __init__(self, key, value, next=None):
        self.key, self.value, self.next = key, value, next
