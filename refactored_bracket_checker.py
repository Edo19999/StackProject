from stack import Stack

def is_opening_bracket(char):
    return char in '({['

def is_closing_bracket(char):
    return char in ')}]'

def brackets_match(opening, closing):
    return (opening == '(' and closing == ')') or \
           (opening == '{' and closing == '}') or \
           (opening == '[' and closing == ']')

def is_balanced(expression):
    stack = Stack()

    for char in expression:
        if is_opening_bracket(char):
            stack.push(char)
        elif is_closing_bracket(char):
            if stack.is_empty():
                return "Несбалансированно"
            top_element = stack.pop()
            if not brackets_match(top_element, char):
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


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