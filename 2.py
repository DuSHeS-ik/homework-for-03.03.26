def simple_map(transformation, values):
    result = []
    for value in values:
        result.append(transformation(value))
    return result

input_string = input()

numbers = list(map(int, input_string.split()))

square_function = lambda x: x ** 2

squared_numbers = simple_map(square_function, numbers)

print(squared_numbers)

