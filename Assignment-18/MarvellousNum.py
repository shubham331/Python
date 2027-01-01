def ChkPrime(numList):
    primeList = list()

    for no in numList:
        isPrime = True

        if no <= 1:
            isPrime = False
        else:
            for i in range(2, int(no / 2) + 1):
                if no % i == 0:
                    isPrime = False
                    break

        if isPrime:
            primeList.append(no)

    return primeList