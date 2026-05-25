import math

def factor_chisla(a):
    
    c = math.factorial(a)
    print(f"Шаг 1: Факториал числа {a} = {c}")
    
    
    results = []
    for i in range(c, 0, -1):
        results.append(math.factorial(i))
    
    return results


a = int(input('Введите натуральное целое число: '))
result = factor_chisla(a)
print(f"Результат: {result}")
      