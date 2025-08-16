from stack import Stack

def is_balanced(expression):
    stack = Stack()
    brackets_pairs = {'(': ')', '{': '}', '[': ']'}
    opening_brackets = brackets_pairs.keys()
    closing_brackets = brackets_pairs.values()

    for char in expression:
        if char in opening_brackets:
            stack.push(char)
        elif char in closing_brackets:
            if stack.is_empty():
                return "Несбалансированно"
            top_element = stack.pop()
            if brackets_pairs[top_element] != char:
                return "Несбалансированно"

    if not stack.is_empty():
        return "Несбалансированно"

    return "Сбалансированно"


if __name__ == "__main__":
    test_expressions = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{}",
        "{{[(])]}}",
        "[[{())}]",
    ]

    for expression in test_expressions:
        print(f"{expression}: {is_balanced(expression)}")