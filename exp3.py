try:
     x = # value from the question: 
     y = 10 / x 
     print("Result:", y)
except ZeroDivisionError:
     print("Division by zero error!")
except TypeError: 
    print("Type error occurred!")
else: 
    print("No exception occurred!") 
finally:
print("Execution completed.")    