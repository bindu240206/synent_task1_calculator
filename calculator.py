print("Welcome to Simple Calculator")
num1=float(input("Enter the number: "))
num2=float(input("Enter the number: "))
operation=input("Choose Operation(+,-,*,/,//,%): ")
if operation=='+':
    res=num1+num2
elif operation=='-':
    result=num1-num2
elif operation=='*':
    result=num1*num2
elif operation=='/':
    if num2!=0:
        result=num1/num2
    else:
        result="ERROR! Cannot divisible by zero"
else:
    result="Invalid operation"

print(result)
