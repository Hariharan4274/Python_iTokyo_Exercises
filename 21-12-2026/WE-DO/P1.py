filehandle = open('21-12-2026\WE-DO\students.txt', 'r')
try:
  lines = filehandle.read()
  print(lines)
except:
  print("Exception")
finally:
  print('Complete the execution')
  filehandle.close()