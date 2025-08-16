def get_primes(n) :
    lst = []
    for p in range(2, n) :
        prime='y'
        for i in range(2, p) :
            if (p % i) == 0 : prime = 'n' ; break
        if (prime == 'y') : lst.append(p)
    return lst

n = int(input("양의 정수 n의 값을 입력하시오. "))
primes = get_primes(n)
print(primes)