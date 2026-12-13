

tuple1 = ("Red", "Green", "Blue", "Orange")

try:
    del tuple1[3]
except TypeError as error:
    print("TypeError:", error)

tuple2 = (1, 2, 3, 4)
del tuple2

try:
    print(tuple2)
except NameError as error:
    print("NameError:", error)


