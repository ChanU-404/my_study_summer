def positive(L):
    result = []
    for i in L:
        if i>0:
            result.append(i)
    return result

print(positive([1,-3,2,0,-5,6]))