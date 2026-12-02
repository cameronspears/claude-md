import sys
def count_primes(n):
    c = 0
    for i in range(2, n):
        p = True
        for j in range(2, i):
            if i % j == 0:
                p = False
        if p:
            c += 1
    return c
if __name__ == "__main__":
    print(count_primes(int(sys.argv[1]) if len(sys.argv) > 1 else 6000))
