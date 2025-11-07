for nombre in range (1,101):
    if nombre % 3  == 0 and nombre % 5 == 0:
        print(f'FizzBuzz')
    elif nombre % 3 == 0 :
        print(f'Fizz')
    elif nombre % 5 == 0:
        print(f'Buzz')
    else:
        print(f'{nombre}')