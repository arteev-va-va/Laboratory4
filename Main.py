def check_number(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"


number = int(input("Enter a number: "))
result = check_number(number)
print(result)