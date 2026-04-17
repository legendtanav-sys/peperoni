try:
    num1, num2 = eval(input("two numbers, seperated by a comma"))
    result = num1 / num2
    print("result is", result)
    # the line is too long

except ZeroDivisionError:   
    print("the division has zero errors ! !")

except SyntaxError:   
    print("the comma is missing. enter numbers seperated like this 1, 2")

except:  
    print("wrong: ")

else:  
    print("no exceptions!!! ")

finally:
    print("this will execute no matter what.")