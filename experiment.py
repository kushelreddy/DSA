


def modify_data(numbers, count):
    numbers.append(4)
    count += 1

    numbers = [100, 200]
    numbers.append(300)

    print("Inside:", numbers, count)


values = [1, 2, 3]
counter = 10

modify_data(values, counter)

print("Outside:", values, counter)

import utils.session
d = {'a': 10, 'b': 20}
print(10 in d)
print('a' in d)
