Num1 = input("please enter first :")
operator = input ("enter operator (+,-,%,*,/) :")
Num2 = input("please enter second number :")


addition = int(Num1) + int(Num2)
subtraction = int(Num1) - int(Num2)
multiplication = int(Num1) * int(Num2)
division = int(Num1) / int(Num2)
modulus = int(Num1) % int(Num2)


if operator == "+" :
    print(addition )
elif operator == "-" :
    print(subtraction)
elif operator == "*" :
    print(multiplication)
elif operator == "/" :
    print(division)        
else :
    print(modulus)


