
"""
    Given a number n, find all prime numbers less than or equal to n.
    """

def sieve(n):
    is_prime = [True] * (n+1)
    is_prime[0] = False
    is_prime[1] = False
    p=2
    
    for i in range(2,int(n**0.5)+1):
        for j in range(p*p,n+1,p):
            is_prime[j] = False
        p += 1
            
    res = []
    for _ in range(2,n+1):
        if is_prime[_]:
            res.append(_)
                    
    
    
    return res
            


print(sieve(10))
print(sieve(20))
print(sieve(100))