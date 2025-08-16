class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("pop from empty stack")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("peek from empty stack")

    def size(self):
        return len(self.items)


if __name__ == "__main__":
    stack = Stack()

    print("Стек пуст:", stack.is_empty())
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print("Стек пуст:", stack.is_empty())
    print("Размер стека:", stack.size())
    print("Верхний элемент:", stack.peek())
    print("Удаляем элемент:", stack.pop())
    print("Теперь верхний элемент:", stack.peek())
    print("Размер стека после удаления:", stack.size())