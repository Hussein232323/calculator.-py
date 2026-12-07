#_calculator

num1=float(input("Enter your first number :"))
oper=input("choose an operation (+,-,*,/,%) :")
num2=float(input("Enter your second number :"))

if oper=="+":
    result=num1+num2
    print(num1,"+",num2,"=",result)

elif oper=="-":
    result=num1-num2
    print(num1,"-",num2,"=",result)

elif oper=="*":
    result=num1*num2
    print(num1,"*",num2,"=",result)

elif oper=="/":
    if num2=="0":
        print("error")

    result=num1/num2
    print(num1,"/",num2,"=",result)

elif oper=="%":
    result=num1%num2
    print(num1,"%",num2,"=",result)

else:
    print("sorry")                
