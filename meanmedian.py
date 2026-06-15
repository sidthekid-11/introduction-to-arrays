def am(ar,ars):
    ts = 0
    for i in range(ars):
        ts += ar[i]
    return ts / ars

def med(ar,ars):
    ar = sorted(ar)
    if(ars % 2 != 0):
        return ar[ars // 2]
    else:
        return (ar[(ars - 1)// 2] + ar[(ars)// 2]) / 2.0
    
ar = [4,5,3,4,5]
ars = len(ar)
print("Mean =",am(ar,ars))
print("Median =",med(ar,ars))