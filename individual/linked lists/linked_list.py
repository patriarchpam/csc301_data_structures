"""
Simple Singly Linked List in Python
-----------------------------------
Covers:
  1. Node & pointer basics (how references link nodes together)
  2. Insertion at the beginning
  3. Insertion at the end
  4. Insertion at any position (0-based index)
  5. Insertion at the middle using slow & fast pointers
  6. Finding the middle node using slow & fast pointers
"""


class Node:
    """Represents a single element (node) in the linked list."""

    def __init__(self, data):
        self.data = data  # The value stored in this node
        self.next = None  # Pointer (reference) to the next node; None means end of list


class LinkedList:
    """Singly linked list that tracks the first node via `self.head`."""

    def __init__(self):
        # `head` is a pointer to the very first node. None means the list is empty.
        self.head = None

    # ------------------------------------------------------------------
    # 1. INSERT AT BEGINNING  (Time: O(1))
    # ------------------------------------------------------------------
    def insert_at_beginning(self, data):
        """
        Creates a new node and places it before the current head.

        Before: head -> [10] -> [20] -> None
        Step 1: new_node.next = head   ([5] -> [10] -> [20] -> None)
        Step 2: head = new_node        (head -> [5] -> [10] -> [20] -> None)
        """
        new_node = Node(data)
        new_node.next = self.head  # Point new node to the old first node
        self.head = new_node       # Move head pointer to the new node

    # ------------------------------------------------------------------
    # 2. INSERT AT END  (Time: O(n))
    # ------------------------------------------------------------------
    def insert_at_end(self, data):
        """
        Walks from `head` using a `current` pointer until the last node
        (whose `.next` is None), then links the new node there.
        """
        new_node = Node(data)

        # Edge case: if the list is empty, the new node becomes the head
        if self.head is None:
            self.head = new_node
            return

        # Start a pointer at the head and walk to the last node
        current = self.head
        while current.next is not None:
            current = current.next  # Advance the pointer one step forward

        # `current` is now the last node; attach `new_node` after it
        current.next = new_node

    # ------------------------------------------------------------------
    # 3. INSERT AT ANY POSITION  (Time: O(n))
    # ------------------------------------------------------------------
    def insert_at_position(self, data, position):
        """
        Inserts a node at a 0-based `position` (0 = beginning).

        To insert at `position`, we stop a `prev` pointer at `position - 1`,
        then rewire:
            new_node.next = prev.next
            prev.next = new_node
        """
        if position < 0:
            raise ValueError("Position must be 0 or greater.")

        # Position 0 is just inserting at the beginning
        if position == 0:
            self.insert_at_beginning(data)
            return

        # Walk `prev` pointer to the node right before `position`
        prev = self.head
        for _ in range(position - 1):
            if prev is None:
                raise IndexError(f"Position {position} is out of bounds.")
            prev = prev.next

        if prev is None:
            raise IndexError(f"Position {position} is out of bounds.")

        new_node = Node(data)
        new_node.next = prev.next  # New node points to what `prev` used to point to
        prev.next = new_node       # `prev` now points to the new node

    # ------------------------------------------------------------------
    # 4. INSERT AT MIDDLE USING SLOW & FAST POINTERS  (Time: O(n))
    # ------------------------------------------------------------------
    def insert_at_middle(self, data):
        """
        Uses two pointers (`slow` and `fast`) to find the middle in one pass
        without counting the length first:
          - `slow` moves 1 step per iteration
          - `fast` moves 2 steps per iteration

        When `fast` reaches the end, `slow` is at the middle node.
        We then insert `new_node` right after `slow`.

        Example (even): [10] -> [30] -> None
          start: slow=10, fast=10
          fast.next.next is None, so loop stops immediately.
          Insert after slow (10) -> [10] -> [20] -> [30] -> None
        """
        new_node = Node(data)

        # Edge case: empty list
        if self.head is None:
            self.head = new_node
            return

        slow = self.head  # Moves 1 step at a time
        fast = self.head  # Moves 2 steps at a time

        # Stop when `fast` cannot take 2 more steps
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Insert `new_node` right after `slow`
        new_node.next = slow.next
        slow.next = new_node

    # ------------------------------------------------------------------
    # 5. FIND MIDDLE NODE USING SLOW & FAST POINTERS  (Time: O(n))
    # ------------------------------------------------------------------
    def find_middle(self):
        """
        Classic slow/fast pointer example: returns the middle node's data.
        (For even-length lists, returns the second of the two middle nodes.)
        """
        if self.head is None:
            return None

        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next       # 1 step
            fast = fast.next.next  # 2 steps

        return slow.data

    # ------------------------------------------------------------------
    # HELPER: DISPLAY THE LIST
    # ------------------------------------------------------------------
    def display(self):
        """Prints all nodes from `head` to `None`."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next
        parts.append("None")
        print(" -> ".join(parts))


# ----------------------------------------------------------------------
# DEMO
# ----------------------------------------------------------------------
if __name__ == "__main__":
    ll = LinkedList()

    print("1. Insert at beginning (10, then 5):")
    ll.insert_at_beginning(10)
    ll.insert_at_beginning(5)
    ll.display()  # 5 -> 10 -> None

    print("\n2. Insert at end (30, then 40):")
    ll.insert_at_end(30)
    ll.insert_at_end(40)
    ll.display()  # 5 -> 10 -> 30 -> 40 -> None

    print("\n3. Insert at middle using slow & fast pointers (20):")
    ll.insert_at_middle(20)
    ll.display()  # 5 -> 10 -> 20 -> 30 -> 40 -> None

    print("\n4. Insert at position 2 (15):")
    ll.insert_at_position(15, 2)
    ll.display()  # 5 -> 10 -> 15 -> 20 -> 30 -> 40 -> None

    print("\n5. Find middle element using slow & fast pointers:")
    print("Middle element:", ll.find_middle())  # 20
