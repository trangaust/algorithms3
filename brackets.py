class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

def check_brackets(expression):
    matching = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    opening = set('([{')

    stack = Stack()

    for char in expression:
        if char in opening:
            stack.push(char)
        elif char in matching:
            if stack.is_empty():
                return False
            if stack.peek() != matching[char]:
                return False
            stack.pop()
    return stack.is_empty()

if __name__ == "__main__":
    user_input = input("\nВведите выражение для проверки: ")
    while user_input:
        if check_brackets(user_input):
            print("Верная скобочная последовательность")
        else:
            print("Неверная скобочная последовательность")
        user_input = input("\nВведите выражение для проверки: ")