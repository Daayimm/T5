
"""
    Given N number of bottles in which one bottle is poisoned. 
    So the task is to find out the minimum number of rats required to identify the poisoned bottle.
    A rat can drink any number of bottles at a time and if any of the taken 
    bottles is poisonous, then the rat dies and cannot drink anymore.
    """
    
import math

def minRats(n):
    return math.ceil(math.log2(n))


n = 1025; 
print("Minimum ", end = "")
print(minRats(n), end = " ")
print("rat(s) are required")


