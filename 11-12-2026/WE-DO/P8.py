

tuple1 = (1, 3, 5, 7, 9)
tuple2 = (2, 4, 6, 8, 10)
tuple3 = ("Hello", "World")
tuple4 = ("Hello",)
tuple5 = ("Red", "Green", "Blue")
str1 = "abc"

print("Concatenated Tuple:", tuple1 + tuple2)

new_tuple = tuple1 + (6,)
print("After appending 6:", new_tuple)

new_tuple = new_tuple + (7, 8, 9)
print("After appending 7, 8, 9:", new_tuple)

print("Repeated Tuple (3 times):", tuple3 * 3)
print("Repeated Tuple (4 times):", tuple4 * 4)
print("'Green' in tuple5:", "Green" in tuple5)
print("'Green' not in tuple5:", "Green" not in tuple5)

try:
    print(tuple4 + str1)
except TypeError:
    print("Tuple + String: TypeError")


