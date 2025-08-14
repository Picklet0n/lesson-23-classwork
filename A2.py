test_dict = {'codingal':2 , 'is':2, 'best':2 , 'for':2 , 'coding':1}

K = 2

print(test_dict)
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res += 1

print("The frequency of 2 is: ", res)
