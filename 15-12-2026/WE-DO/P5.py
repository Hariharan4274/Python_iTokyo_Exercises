message = input("Enter the message: ")

letters = 0
digits = 0
spaces = 0
symbols = 0
no_spaces_message = ""

for char in message:
  if char.isalpha():
    letters += 1
    no_spaces_message += char
  elif char.isdigit():
    digits += 1
    no_spaces_message += char
  elif char.isspace():
    spaces += 1
  else:
    symbols += 1
    no_spaces_message += char

print(f"Letters: {letters}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")
print(f"Other symbols: {symbols}")
print(f"Message without spaces: {no_spaces_message}")
