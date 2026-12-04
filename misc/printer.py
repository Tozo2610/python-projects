n=int(input("TOTAL NUMBER OF PAGES: "))
for i in range(1,n+1,2):
    if i+2<=n:
        print(i,end=",")
    else:
        print(i,end="")
print()
for i in range(2,n+1,2):
    if i+2<=n:
        print(i,end=",")
    else:
        print(i,end="")
print()