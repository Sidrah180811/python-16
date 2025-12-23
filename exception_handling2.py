try:
    num1,num2= eval(input("Enter two numbers seperated by commas"))
    result= num1/num2
    print("The result is: ",result)

except ZeroDivisionError:
    print("Number cannot be divided by 0")
except SyntaxError:
    print("There should be a comma seperating the 2 values")
except: 
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("Hello")