def arithmetic_operation(operation):
    operations = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y if y != 0 else float('inf')
    }
    return operations.get(operation)


def main():
    while True:
        num1 = float(input("Введите первое число: "))
        operation = input("Введите знак операции (+,-,*,/): ")
        num2 = float(input("Введите второе число: "))

        func = arithmetic_operation(operation)

        if not func:
            print("Некорректная операция. Допускаются только +,-,*,/")
            continue

        result = func(num1, num2)
        if isinstance(result, float) and result == float('inf'):
            print("Ошибка: деление на ноль!")
        else:
            print(f"Результат: {num1} {operation} {num2} = {result}")

if __name__ == "__main__":
    main()