def me(a,s):
    temp = a[0]
    for i in range(1,s):
        temp = min(temp, a[i])
    return temp
def mae(a,s):
    temp = a[0]
    for i in range(1,s):
        temp = max(temp, a[i])
    return temp
a = [1,2,23,45,65,3]
size = len(a)
print("Min element =",me(a,size))
print("Max element =",mae(a,size))