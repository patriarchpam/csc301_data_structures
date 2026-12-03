/**
 * Simple Singly Linked List in Java
 * ---------------------------------
 * Covers:
 *   1. Node & reference ("pointer") basics
 *   2. Insertion at the beginning
 *   3. Insertion at the end
 *   4. Insertion at any position (0-based index)
 *   5. Insertion at the middle using slow & fast pointers
 *   6. Finding the middle node using slow & fast pointers
 */
public class LinkedListDemo {

    // Each Node holds a value and a reference (pointer) to the next Node.
    static class Node {
        int data;
        Node next; // null means this is the end of the list

        Node(int data) {
            this.data = data;
            this.next = null;
        }
    }

    // `head` points to the very first node. null means the list is empty.
    private Node head;

    // ------------------------------------------------------------------
    // 1. INSERT AT BEGINNING  (Time: O(1))
    // ------------------------------------------------------------------
    // Before: head -> [10] -> [20] -> null
    // Step 1: newNode.next = head   ([5] -> [10] -> [20] -> null)
    // Step 2: head = newNode        (head -> [5] -> [10] -> [20] -> null)
    public void insertAtBeginning(int data) {
        Node newNode = new Node(data);
        newNode.next = head; // Point new node to the old first node
        head = newNode;      // Move head pointer to the new node
    }

    // ------------------------------------------------------------------
    // 2. INSERT AT END  (Time: O(n))
    // ------------------------------------------------------------------
    // Walks from `head` using a `current` pointer until the last node
    // (whose `.next` is null), then links `newNode` there.
    public void insertAtEnd(int data) {
        Node newNode = new Node(data);

        // Edge case: if the list is empty, the new node becomes the head
        if (head == null) {
            head = newNode;
            return;
        }

        // Start a pointer at head and walk to the last node
        Node current = head;
        while (current.next != null) {
            current = current.next; // Advance pointer one step forward
        }

        // `current` is now the last node; attach `newNode` after it
        current.next = newNode;
    }

    // ------------------------------------------------------------------
    // 3. INSERT AT ANY POSITION  (Time: O(n))
    // ------------------------------------------------------------------
    // Inserts a node at a 0-based `position` (0 = beginning).
    // We stop a `prev` pointer at `position - 1`, then rewire:
    //   newNode.next = prev.next;
    //   prev.next = newNode;
    public void insertAtPosition(int data, int position) {
        if (position < 0) {
            throw new IllegalArgumentException("Position must be 0 or greater.");
        }

        // Position 0 is just inserting at the beginning
        if (position == 0) {
            insertAtBeginning(data);
            return;
        }

        // Walk `prev` pointer to the node right before `position`
        Node prev = head;
        for (int i = 0; i < position - 1; i++) {
            if (prev == null) {
                throw new IndexOutOfBoundsException("Position " + position + " is out of bounds.");
            }
            prev = prev.next;
        }

        if (prev == null) {
            throw new IndexOutOfBoundsException("Position " + position + " is out of bounds.");
        }

        Node newNode = new Node(data);
        newNode.next = prev.next; // New node points to what `prev` used to point to
        prev.next = newNode;      // `prev` now points to the new node
    }

    // ------------------------------------------------------------------
    // 4. INSERT AT MIDDLE USING SLOW & FAST POINTERS  (Time: O(n))
    // ------------------------------------------------------------------
    // Two pointers start at `head`:
    //   - `slow` moves 1 step per iteration
    //   - `fast` moves 2 steps per iteration
    //
    // When `fast` reaches the end, `slow` is at the middle node.
    // We then insert `newNode` right after `slow`.
    public void insertAtMiddle(int data) {
        Node newNode = new Node(data);

        // Edge case: empty list
        if (head == null) {
            head = newNode;
            return;
        }

        Node slow = head; // Moves 1 step at a time
        Node fast = head; // Moves 2 steps at a time

        // Stop when `fast` cannot take 2 more steps
        while (fast.next != null && fast.next.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }

        // Insert `newNode` right after `slow`
        newNode.next = slow.next;
        slow.next = newNode;
    }

    // ------------------------------------------------------------------
    // 5. FIND MIDDLE NODE USING SLOW & FAST POINTERS  (Time: O(n))
    // ------------------------------------------------------------------
    // Classic slow/fast pointer example: returns the middle node's data.
    // (For even-length lists, returns the second of the two middle nodes.)
    public Integer findMiddle() {
        if (head == null) {
            return null;
        }

        Node slow = head;
        Node fast = head;

        while (fast != null && fast.next != null) {
            slow = slow.next;      // 1 step
            fast = fast.next.next; // 2 steps
        }

        return slow.data;
    }

    // ------------------------------------------------------------------
    // HELPER: DISPLAY THE LIST
    // ------------------------------------------------------------------
    public void display() {
        Node current = head;
        while (current != null) {
            System.out.print(current.data + " -> ");
            current = current.next;
        }
        System.out.println("null");
    }

    // ------------------------------------------------------------------
    // DEMO
    // ------------------------------------------------------------------
    public static void main(String[] args) {
        LinkedListDemo ll = new LinkedListDemo();

        System.out.println("1. Insert at beginning (10, then 5):");
        ll.insertAtBeginning(10);
        ll.insertAtBeginning(5);
        ll.display(); // 5 -> 10 -> null

        System.out.println("\n2. Insert at end (30, then 40):");
        ll.insertAtEnd(30);
        ll.insertAtEnd(40);
        ll.display(); // 5 -> 10 -> 30 -> 40 -> null

        System.out.println("\n3. Insert at middle using slow & fast pointers (20):");
        ll.insertAtMiddle(20);
        ll.display(); // 5 -> 10 -> 20 -> 30 -> 40 -> null

        System.out.println("\n4. Insert at position 2 (15):");
        ll.insertAtPosition(15, 2);
        ll.display(); // 5 -> 10 -> 15 -> 20 -> 30 -> 40 -> null

        System.out.println("\n5. Find middle element using slow & fast pointers:");
        System.out.println("Middle element: " + ll.findMiddle()); // 20
    }
}
