filehandle = open('21-12-2026\WE-DO\students.txt', 'r')
try:
  line = filehandle.readlines()
  print(line)
except:
  print("Exception")
finally:
  print('Complete the execution')
  filehandle.close()