inpt = input("Enter string: ")
n=len(inpt)
for i in range(1<<n):
    subset=[]
    for j in range(n):
        if i &(1<<j):
            subset.append(inpt[j])
    print(subset)
    