"""To-Do List Manager using a singly linked list."""

MAX_TASKS = 50


class Node:
    def __init__(self, title):
        self.title = title
        self.done = False
        self.next = None


class TodoList:
    def __init__(self, capacity=MAX_TASKS):
        self.head = None
        self.size = 0
        self.capacity = capacity

    def add(self, title):
        title = title.strip()
        if not title:
            return "Task cannot be empty."
        if self.size >= self.capacity:
            return "List is full."
        node = Node(title)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        self.size += 1
        return "Task added."

    def _check(self, pos):
        """Return an error message, or None if the position is valid."""
        if self.head is None:
            return "List is empty."
        if pos < 1 or pos > self.size:
            return "Invalid task number."
        return None

    def _node_at(self, pos):
        current = self.head
        for _ in range(pos - 1):
            current = current.next
        return current

    def _unlink(self, pos):
        if pos == 1:
            node = self.head
            self.head = node.next
        else:
            previous = self._node_at(pos - 1)
            node = previous.next
            previous.next = node.next
        node.next = None
        return node

    def complete(self, pos):
        error = self._check(pos)
        if error:
            return error
        self._node_at(pos).done = True
        return "Task marked complete."

    def delete(self, pos):
        error = self._check(pos)
        if error:
            return error
        node = self._unlink(pos)
        self.size -= 1
        return f"Deleted: {node.title}"

    def reorder(self, old, new):
        error = self._check(old) or self._check(new)
        if error:
            return error
        node = self._unlink(old)
        if new == 1:
            node.next = self.head
            self.head = node
        else:
            previous = self._node_at(new - 1)
            node.next = previous.next
            previous.next = node
        return "Task moved."

    def display(self):
        if self.head is None:
            return "List is empty."
        lines = []
        current, number = self.head, 1
        while current:
            mark = "x" if current.done else " "
            lines.append(f"{number}. [{mark}] {current.title}")
            current, number = current.next, number + 1
        return "\n".join(lines)


def read_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return 0  # 0 is always an invalid task number


def main():
    todo = TodoList()
    while True:
        print("\n--- TO-DO LIST ---")
        print("1.Add  2.Complete  3.Delete  4.Reorder  5.Display  6.Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            print(todo.add(input("Task: ")))
        elif choice == "2":
            print(todo.complete(read_number("Task number: ")))
        elif choice == "3":
            print(todo.delete(read_number("Task number: ")))
        elif choice == "4":
            old = read_number("Move task number: ")
            new = read_number("To position: ")
            print(todo.reorder(old, new))
        elif choice == "5":
            print(todo.display())
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
