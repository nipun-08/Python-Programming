# for i in range(1,6):
#     for j in range(i):
#         print("*",end="")
#     print()  #Here it works like \n

# for i in range(1,6):
#     for j in range(i):
#         print(i,end=" ")
#     print()

# for i in range(1,6):
#     for j in range(i):
#         print(j,end=" ")
#     print()

# c=1
# for i in range(1,6):
#     for j in range(i):
#         print(c,end=" ")
#         c+=1
#     print()


# for i in range(1,6):
#     for j in range(i):
#         print(chr(64+i),end=" ")
#     print()

#pyramid pattern printing

for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()
