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
        return [] #negative or zero return empty list 
    fib = [0,1]    # starting with the first two numbers
    while len(fib) < n:  # generating a sequence until n terms
       fib.append(fib[-1] + fib[-2])
       return fib[:n] #slice in case n is equal to 1 so we only return [0]


"""
The function below receives a list of numbers (nums) 
and returns a list of even numbers from nums in ascending order.

Example:
    nums = [1, 3, 2, 27, 50, 17, 8, 4, 98, 22]
    return [2, 4, 8, 22, 50, 98]
"""
def even(nums: list[int]) -> list[int]: 
   evens = []   
   for num in nums:
    if num % 2 == 0:      
       evens.append(num)   
    return sorted(even)  


"""
The function below receives a list of numbers (nums) 
and returns a list of odd numbers from nums in descending order.

Example:
    nums = [1, 3, 2, 27, 50, 17, 8, 4, 98, 22]
    return [27, 17, 3, 1]
"""
def odd(nums: list[int]) -> list[int]:
    odds =[]
    for num in nums:
      if num % 2 != 0:
        odds.append(num)
    return sorted(odds, reverse = True)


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
     # I think I’ll need to loop through the list and separate even and odd numbers.
    # Then I can find the sum of all even numbers and the sum of all odd numbers.
    # After that, I can use conditionals to compare which sum is greater.
    # If both sums are the same, I should return "Tie".
    # Still trying to figure out the best way to handle empty lists and edge cases.
    return ""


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
def is_prime(n):
    return False
#I'm still learning about ValueError and hot to handle it and check prime numbers 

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
# I think this one will require string slicing and using parts of the first
# and last name. I noticed the examples take some letters from both names.
# Still figuring out how to pattern-match it correctly.
    return ""