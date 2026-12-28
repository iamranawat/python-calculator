import operator

operations = {'1': operator.add, '2': operator.sub, '3': operator.mul,
              '4': operator.truediv, '5': operator.mod, '6': operator.pow}

print('Welcome to Python Calculator')
while True:
    print('\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Modulus\n6. Power\n0. Exit')
    choice = input('Enter your choice: ')
    if choice == '0':
        break
    if choice not in operations:
        print('Invalid choice')
        continue
    try:
        a = float(input('Enter first number: '))
        b = float(input('Enter second number: '))
        print('Result:', operations[choice](a, b))
    except (ValueError, ZeroDivisionError, OverflowError) as error:
        print('Error:', error)
