# 1

def some_func(input: int) -> bool:
   return True if input % 2 == 0 else False


some_func(1512312541256)

"""1) операция % сложность О(1) тк целое число, 
    2) операция == О(1)
    3) конструкция if - True, else - False O(1)
    Итоговая сложность О(1)"""

# 2

def some_func2(arr: list[int]) -> int:
   return arr[len(arr) - 5]
""" 1) операция -5 О(1)
    2) операция len() О(1)
    3) обращение к одному элементу листа по индексу О(1)
    Итог: О(1)"""

# 3

def some_func3(arr: list[int]) -> None:
   for i in range(len(arr)):
       print(1)


some_func3([1,5,67,73,45,1,2])

""" 1) len(arr) сложность О(1)
    2) range() O(1)
    3) for i O(n) где n=len(arr)
    4) print() O(1)
    Итог O(n)"""

# 4

x: int = 5
res: int = 0
for i in range(x):
   res += 1

""" 1) присваивания х и res оба по О(1)
    2) range(x) O(1)
    3) for i O(n) где n=x
    4) += 1 присваивание и сложение оба по О(1)
    Итог О(n)"""

# 5

x: int = 5643232
res: int = 0
for i in range(1035456):
   res += x

""" 1) присваивание x, res О(1)
    2) range() O(1)
    3) for i O(1) ибо константа в ренже
    4) += 1 присваивание и сумма оба по О(1)"""

# 6

x: int = 5
res: int = 0
for i in range(x):
   for j in range(x):
       res += 1

""" 1) Присваивание x, res O(1)
    2) во внешнем цикле ренж О(1), for i O(x)
    3) во внутреннем цикле ренж О(1), for j O(x)
    4) внутренний цикл создается каждую итерацию внешнего,
    т.е. ренж О(х), for j O(x*x)
    5) res+=1 O(1)
    Итог О(x**2)"""

# 7

def interesting_func(power: int) -> None:
   num = 2
   nextPower = 1

   while nextPower <= power:
       print(num)
       num *= 2
       nextPower+=1

""" 1) инициализация num, nextPower O(1)
    2) nP <= p O(1)
    3) print O(1)
    4) nP += 1 O(1)
    5) операции в теле цикла будет выполнятся пока не while,
    т.е. засчет nP+=1 O(power-1) = O(power) они будут домножены на power ну и само условие тоже
    Итог О(power)"""

# 8

def interesting_func2(val: int) -> None:
   num = 2
 
   while num <= val:
       num *= 3


"""
    1) инициализация num O(1)
    2) условие num <= val O(1)
    3) num *= 3 O(1)
    4) цикл выполняется, пока num (начальное 2) при умножении на 3 не превысит val.
       Количество итераций k растет как логарифм: 2 * 3^k <= val, т.е. k <= log3(val/2).
       значит, тело цикла и условие выполнятся O(log(3, val/2)) = О(log(3, val)) раз.
    Итог: O(log(3, val))
"""

# 9

def some_func4(arr: list[int]) -> None:
   for i in range(len(arr)):
       print(arr)


some_func4([1,5,67,73,45,1,2])

"""
1) len(arr) O(1)
2) for i O(n), n=len(arr)
3) print(arr) выводит поэлементно список т.е. О(n)
4) в общем: n итераций * O(n) на каждый принт.
Итог: O(n * n) = O(n^2)
"""

# 9

def find_pairs(numbers: list[int]) -> int:
    n: int = len(numbers)
    count: int = 0
    
    for i in range(n):
        for j in range(i + 1, n):
            if numbers[i] + numbers[j] == 0:
                count += 1
    
    return count

"""
1) инициализация n, count; len() O(1)
2) внешний цикл for i выполняется n раз
3) внутренний цикл for j in range(i + 1, n) выполняется:
сначала n-1 раз, в конце 0 раз, Sa = ((n-1)+0) / 2 * n) = (n**2 - n) / 2
т.е. О((n**2 - n) / 2) = О(n**2)
4) сравнение и сложение внутри вложки O(1)
5) общее количество операций: n * (n/2) * O(1) = n**2 / 2
Итог: O(n**2)
"""

# 10

def find_pairs_optimized(numbers: list[int]) -> None:
    number_set = set()
    count = 0
    
    for num in numbers:
        if -num in number_set:
            count += 1
            
        number_set.add(num)
    
    return count

"""
1) инициализация set() и count O(1)
2) for num in O(n)
3) проверка 'if -num in number_set' O(1) — поиск в хэш-таблице (set) по гуглу это константа
4) count += 1 и number_set.add(num) O(1)
5) итог по операциям: n итераций * O(1) внутри.
Итог: O(n)
"""