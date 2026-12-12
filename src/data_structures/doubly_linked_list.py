"""Doubly linked list implemented from scratch.

The specification forbids ready-made containers such as ``dict`` and
``set``; a plain Python list is allowed, but the watch history needs
efficient removal of arbitrary elements (the DeleteMovie command), which
is exactly what a doubly linked list provides: once a node is found, it
is unlinked in O(1) without shifting any other element.

Iteration order: head -> tail, i.e. from the oldest entry to the newest.
"""


class DLLNode:
    """A single node holding a value and two links."""

    __slots__ = ("value", "prev", "next")

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Doubly linked list with O(1) append, O(1) remove-last and O(1)
    unlink of a known node."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def append(self, value):
        """Add ``value`` at the end (newest side) of the list. O(1)."""
        node = DLLNode(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self._size += 1

    def remove_last(self):
        """Remove and return the last value, or None if the list is empty."""
        if self.tail is None:
            return None
        node = self.tail
        self.remove_node(node)
        return node.value

    def remove_node(self, node):
        """Unlink a node that is known to belong to this list. O(1)."""
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = None
        node.next = None
        self._size -= 1

    def iter_nodes(self):
        """Yield the nodes from head (oldest) to tail (newest)."""
        node = self.head
        while node is not None:
            yield node
            node = node.next

    def __iter__(self):
        """Yield the stored values from head (oldest) to tail (newest)."""
        node = self.head
        while node is not None:
            yield node.value
            node = node.next
