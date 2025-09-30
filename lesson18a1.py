try:
    num1 = int(input("Emter a number"))
    num2 = int(input("Enter a number"))
    result = num1/num2
    print(f"Result is : {result}")
    print(f"Result is : {result1}")

except ZeroDivisionError:
    print("Divison is by zero is not allowed")
except ValueError:
    print("Please enter numerical value")
except NameError:
    print(NameError)
except:
    print("Some error has occured")
finally:    
    print("I will excute no matter what happens")