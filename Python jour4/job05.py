def calcule(num1,operator,num2):
    if operator == '+':
        return num1+num2
    elif operator == '-':
        return num1-num2
    elif operator == '*':
        return num1*num2
    elif operator == '/':
        return num1/num2
    elif operator == '%':
        return num1%num2
num1 = int(input('Choisissez un nombre :'))
operator = input('Choisissez une opération :')
num2 = int(input('Choisissez un nombre :'))
print(calcule(num1,operator,num2))