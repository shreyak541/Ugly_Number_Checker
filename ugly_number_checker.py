def prime_factorization(number):
    if number < 0:
        return ("Only positive numbers can be ugly numbers")
    else:
        factors = []
        while number % 2 == 0:
            factors.append(2)
            number //= 2
        
        i = 3
        while i * i <= number:
            while number % i == 0:
                factors.append(i)
                number //= i
            i += 2

        if number > 2:
            factors.append(number)

    return factors

def ugly_number_checker(factors):
    for i in factors:
        if i == 2 or i == 3 or i == 5:
            continue
        else:
            return("It's Not an Ugly Number")
    return("It's an Ugly Number!")


print("                    Ugly Number Checker                   ")
print("----------------------------------------------------------")

number = int(input("\nEnter a number: "))
factors = prime_factorization(number)

print(ugly_number_checker(factors))