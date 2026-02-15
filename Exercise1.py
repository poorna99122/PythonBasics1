weight =  float(input('Wight :'))
typeOfWeight = input('(K)g or (L)bs:')
finalWeight = 1
if typeOfWeight.upper() == 'K':
    finalWeight = weight / 2.2
elif typeOfWeight.upper() == 'L':
    finalWeight = weight * 2.2

print(finalWeight)