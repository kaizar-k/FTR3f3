import math

def binom_tail(x, n, p):
    total = 0
    for r in range(x, n + 1):
        probability = (math.factorial(n) / (math.factorial(r) * math.factorial(n - r))) * (p**r) * ((1 - p)**(n - r))
        total = total + probability
    return total
