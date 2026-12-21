# list1 = [1,2,3,4,5,7]
# try:
#     a=int(input("Enter first number: "))
#     b=int(input("Enter second number: "))
#     result = a/b
#     print(list1[92])
# except ValueError:
#     print("Enter the correct value")
# except ZeroDivisionError:
#     print("You have entered second argument as 0")
# except IndexError:
#     print("Index to access the element is out of range")
# else:
#     print("No exception are encountered")
# finally:
#     print("Executed during the exception and not during the exception")

filehandle = open('Input.txt',  'r')
writeMode = open('Output3.txt', 'w')

try:
  lines = filehandle.read()
  print(lines)
  writeMode.write(lines)
except:
  print("Exception")
finally:
  print('Complete the execution')
  filehandle.close()
  writeMode.close()