number1 = int(input("Enter a number :"))
number2 = int(input("Enter a number :"))

def greater_val(x,y):
    if(number1>number2):
        print(number1,"is greater than",number2)

    elif(number1<number2):
        print(number2,"is greater than",number1)

    else:
        (number1,"is equal to",number2)


greater_val(number1,number2)



