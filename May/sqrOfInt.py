

"""
Given a positive integer n, find its square root. 
If n is not a perfect square, then return floor of √n
"""


def squareRoot(n):
    
    low = 1
    high = n
    while (low <= high):
        mid = (low+high) // 2
        if (mid * mid > n):
            high = mid - 1
        elif (mid*mid <= n):
            low = mid + 1
            result = mid
    return result 



print(squareRoot(16))

print(squareRoot(3))

print(squareRoot(11))







