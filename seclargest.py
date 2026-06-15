def sl(a,a_s):
    largest = secondlargest = -7869794869647895
    for i in range(a_s):
        if a[i]>largest:
            secondlargest = largest
            largest = a[i]
        elif(a[i]>secondlargest and a[i] != largest):
            secondlargest = a[i]
    print(secondlargest)
a = [8,9,9,8,6,21,9]
asize = len(a)
sl(a,asize)
