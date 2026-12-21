filehandle = open('21-12-2026\WE-DO\students.txt', 'r')
try:
  line1 = filehandle.readline()
  line2 = filehandle.readline()
  line3 = filehandle.readline()
  print(line1)
  print(line2)
  print(line3)
except:
  print("Exception")
finally:
  print('Complete the execution')
  filehandle.close()