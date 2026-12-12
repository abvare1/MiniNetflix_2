"""User entity of the Mini Netflix system (specification section 3).

Each user has an integer id in [1, 10000], a name and a watch history.
The history itself is a doubly linked list that is owned by the user; the
choice of this structure is discussed in the design report (section 4.3).
"""

from src.data_structures.doubly_linked_list import DoublyLinkedList


class User:
    """One user of the system together with their watch history."""

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        # Movies are appended at the tail, so iterating from head to tail
        # yields the history from the oldest watch to the newest one.
        self.watch_history = DoublyLinkedList()

    def __repr__(self):
        return "User(user_id={}, name={!r})".format(self.user_id, self.name)
