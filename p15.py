def fact(n):
    if n == 1:
        return 1
    else:
        return (n * fact(n-1))


n = int(input("Enter the number: "))
print("Thehjgyutuky factorial of a number is:", fact(n))