op_1=int(input("Enter the operand 1: "))
op_2=int(input("Enter the operand 2: "))
operator = input("Enter the operator: ")

match operator:
  case '+':
    print(op_1+op_2)
  case '-':
      print(op_1-op_2)
  case '*':
      print(op_1*op_2)
  case '/':
      print(op_1/op_2) if not op_2 == 0 else print("Divide by Zero not applicable")
  case '%':
      print(op_1%op_2) if not op_2 == 0 else print("Divide by Zero not applicable")
  case _:
      print("Invalid Operator")