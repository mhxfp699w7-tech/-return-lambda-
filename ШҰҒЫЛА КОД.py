# =================================
# Мінайдар Шұғыла
# Функциялар 6–10 тапсырмалар
# =================================

# 6
def is_even(n):
    return n % 2 == 0

# 7
def average(a, b, c):
    return (a + b + c) / 3

# 8
def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

# 9
def max_in_list(lst):
    maximum = lst[0]
    for x in lst:
        if x > maximum:
            maximum = x
    return maximum

# 10
def reverse_string(s):
    return s[::-1]


# ======= ТЕКСЕРУ =======

print("6 тапсырма")
n = int(input("Сан: "))
print(is_even(n))

print("\n7 тапсырма")
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
print(average(a,b,c))

print("\n8 тапсырма")
n = int(input("n: "))
print(sum_to_n(n))

print("\n9 тапсырма")
lst = list(map(int,input("Сандар: ").split()))
print(max_in_list(lst))

print("\n10 тапсырма")
s = input("Жол: ")
print(reverse_string(s))
