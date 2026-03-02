numbers = range(10, 100)

filtered_numbers = filter(lambda n: n % 9 == 0, numbers)
squared_numbers = map(lambda n: n ** 2, filtered_numbers)
total_sum = sum(squared_numbers)

print(total_sum)