mrng = {101, 102, 103, 106}
aftn = {103, 104, 105, 106}

result1 = mrng.union(aftn)
result2 = mrng | aftn
print(result1 == result2)
print()

result3 = mrng.intersection(aftn)
result4 = mrng & aftn
print(result3 == result4)
print()

result5 = mrng.difference(aftn)
result6 = mrng - aftn
print(result5 == result6)
print()

result7 = aftn.difference(mrng)
result8 = aftn - mrng
print(result1 == result2)
print()

result9 = mrng.symmetric_difference(aftn)
result10 = mrng ^ aftn
print(result9 == result10)
print()

