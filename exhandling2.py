try:
    num1 , num2 = eval(input("Enter two numbers,sperated by coma"))
    result = num1 / num2
    print("Results is",result)

except ZeroDivisionError:
    print("division by zero is error!")
except SyntaxError:
    print("coma is missing. enter numbers seperated by coma like this 1,2")

except:
    print("wrong input")
else:
    print("no exception")

finally:
    print("this will execute no matter what")
