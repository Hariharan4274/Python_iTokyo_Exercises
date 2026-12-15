codes = {'MIC01', 'CAM02', 'TRP03'}

for elements in codes:
    print(elements)

print()

codes.add('LGT04')
codes.update(['CAB05', 'BAT06']) 
codes.remove('CAM02')
codes.discard('MIX07')

for elements in codes:
    print(elements)
