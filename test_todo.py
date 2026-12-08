from todo import TodoList


def make(*titles):
    todo = TodoList()
    for title in titles:
        todo.add(title)
    return todo


# 1. Add and display
assert make("A", "B").display() == "1. [ ] A\n2. [ ] B"
# 2. Edge: empty list
assert TodoList().delete(1) == "List is empty."
# 3. Edge: full list
full = TodoList(capacity=1)
full.add("A")
assert full.add("B") == "List is full."
# 4. Edge: empty task and invalid number
assert make().add("  ") == "Task cannot be empty."
assert make("A").complete(5) == "Invalid task number."
# 5. Complete
t = make("A")
t.complete(1)
assert t.display() == "1. [x] A"
# 6. Delete middle
t = make("A", "B", "C")
t.delete(2)
assert t.display() == "1. [ ] A\n2. [ ] C"
# 7. Reorder last to first, then first to last
t = make("A", "B", "C")
t.reorder(3, 1)
assert t.display() == "1. [ ] C\n2. [ ] A\n3. [ ] B"
t.reorder(1, 3)
assert t.display() == "1. [ ] A\n2. [ ] B\n3. [ ] C"

print("All tests passed.")
