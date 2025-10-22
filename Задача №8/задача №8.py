def steps(n):
    """
    Функция выводит лесенку из чисел от 1 до n.
    Каждая ступенька i содержит числа от 1 до i без пробелов.
    """
    for i in range(1, n + 1):
        print("".join(str(x) for x in range(1, i + 1)))


if __name__ == "__main__":
    n = int(input("Введите число n (не больше 9): "))
    if 1 <= n <= 9:
        steps(n)
    else:
        print("Ошибка: введите число от 1 до 9.")
