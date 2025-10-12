"""
The Fibonacci sequence is a series of numbers where each number
is the sum of the two preceding ones, starting from 0 and 1.
The sequence looks like this:
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

The function below receives an integer n, which represents the n-th term
of the sequence, and must return a list from the first value up to the n-th term.

Example:
    n = 3
    return [0, 1, 1]
"""


def fibonacci(n: int) -> list[int]:
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]

    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + sequence[-2])
    return sequence


"""
The function below receives a list of numbers (nums) 
and returns a list of even numbers from nums in ascending order.

Example:
    nums = [1, 3, 2, 27, 50, 17, 8, 4, 98, 22]
    return [2, 4, 8, 22, 50, 98]
"""


def even(nums: list[int]) -> list[int]:
    even_list = []
    for num in nums:
        if num % 2 == 0:
            even_list.append(num)
    return sorted(even_list)


"""
The function below receives a list of numbers (nums) 
and returns a list of odd numbers from nums in descending order.

Example:
    nums = [1, 3, 2, 27, 50, 17, 8, 4, 98, 22]
    return [27, 17, 3, 1]
"""


def odd(nums: list[int]) -> list[int]:
    odd_list = []
    for num in nums:
        if num % 2 != 0:
            odd_list.append(num)
    return sorted(odd_list)[::-1]


"""
This function receives a list of numbers (nums)
and returns a string that says:

 * 'Odd'  if the sum of odd numbers is greater than the sum of even numbers.
 * 'Even' if the sum of even numbers is greater than the sum of odd numbers.
 * 'Tie'  if both sums are equal.

Example:
    nums = [1, 2, 3]
    sum(odd) = 4, sum(even) = 2 → returns 'Odd'
"""


def even_vs_odd(nums: list[int]) -> str:
    sum_even = sum([num for num in nums if num % 2 == 0])
    sum_odd = sum([num for num in nums if num % 2 != 0])
    return "Tie" if sum_even == sum_odd else "Even" if sum_even > sum_odd else "Odd"


"""
This function checks if 'n' is a prime number.

It should:
 * Return True if n is prime, False otherwise.
 * Raise a ValueError if n is negative or not an integer.

Example:
    is_prime(7) → True
    is_prime(10) → False
    is_prime(-3) → raises ValueError
"""


def is_prime(n: int) -> bool:
    if not isinstance(n, int) or n < 0:
        raise ValueError("")
    if n == 0:
        return False
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            return False
    return True


"""
This function takes in a fullname, short year, 
and campus code ('jhb' or 'cpt') to generate a WeThinkCode_ email address.

Example:
    Input: ('Auston Mtabane', '2024', 'jhb')
    Output: 'aumtajhb024@student.wethinkcode.co.za'

Hint:
    - Use lowercase letters.
    - Look at the pattern of the example carefully.
"""


def generate_email(fullname: str, year: str, campus: str) -> str:
    year = year.strip()
    campus = campus.strip()
    fullname = fullname.strip()
    user_name = f"{fullname.split()[0].strip()[:2].lower()}{fullname.split()[-1].strip()[:3].lower()}{campus}{year[1:]}"

    return f"{user_name}@student.wethinkcode.co.za"
