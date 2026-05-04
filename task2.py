from collections import deque


def is_palindrome(text: str) -> bool:
    # очищаємо рядок: прибираємо пробіли та приводимо до нижнього регістру
    cleaned = "".join(text.lower().split())

    d = deque(cleaned)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False

    return True


def main():
    user_input = input("Введіть рядок: ")

    if is_palindrome(user_input):
        print("Це паліндром")
    else:
        print("Це НЕ паліндром")


if __name__ == "__main__":
    main()