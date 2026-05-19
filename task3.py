def reverse_number(n):
    """Повертає число, записане у зворотному порядку."""
    result = 0
    while n > 0:
        result = result * 10 + n % 10
        n //= 10
    return result


def is_palindrome(n):
    """Повертає True, якщо число є паліндромом."""
    return n == reverse_number(n)


def count_divisors(n):
    """Повертає кількість дільників числа."""
    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count += 1
    return count


def print_report(n, reversed_n, palindrome, divisors):
    """Виводить звіт про число."""
    print(f"Число:            {n}")
    print(f"Задом наперед:    {reversed_n}")
    print(f"Паліндром:        {'Так' if palindrome else 'Ні'}")
    print(f"Кількість дільників: {divisors}")

n = int(input("Введіть ціле додатне число: "))

if n <= 0:
    print("Помилка: число повинно бути додатним!")
else:
    reversed_n = reverse_number(n)
    palindrome = is_palindrome(n)
    divisors = count_divisors(n)
    print_report(n, reversed_n, palindrome, divisors)