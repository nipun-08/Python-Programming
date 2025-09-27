# a="Mississippi"
# # b=list()
# b=[12,13,45,5+2j,"hello"]
# b.append(50)
# b[1]=15
# del(b[0])
# print(b)
# for i in b:
#     print(i, type(i))


# lst=[[1,2,3],[4,5,6],[7,8,9]]
# print(len(lst))
# print(lst[-1][-2])
# for row in lst:
#     for column in row:
#         print(column,end=" ")
#     print()


# lst=[[1,2,3],[4,5,6],[7,8,9]]

# for row in lst:
#     for column in row:
#         if(column%2!=0):
#             print("*",end=" ")
#         else: 
#             print(" ",end=" ")
#     print()



# lst=[[1,2,3],4,5,6,[7,8,9]]
# print(lst)
# for row in lst:
#     if type(row)==list:
#         for column in row:
#             if(column%2==0):
#                 print(column*column,end=" ")
#             else: 
#                 print(column,end=" ")
#         print()
#     else:
#         if(row%2==0):
#             print(row*row)
#         else:
#             print(row)


# limit=int(input("Enter limit"))
# lst=[]
# for i in range(limit):
#     lst.append(eval(input("Enter a number")))
# print(lst)


# import sys
# a=list()
# print(sys.getsizeof(a))                 #this help to get size of list using getsizeof function present in sys class
# print(sys.getsizeof(str("abc")))    



#Methods in List   (methods are the functions inside a class)

# for i in dir(list):
#     if i.startswith("__"):
#         pass
#     else:
#         print(i,end=" ")


#Append

# lst=[]
# lst.append("james")
# list.append(lst,"james")
# a=list.append([],"hal")
# print(a)
# print(lst)

#Insert
# lst=["hello","Bye"]
# lst.insert(1,"hello")
# print(lst)

#Extend
# lst=[]
# lst1=["Hello","bye","hehe"]
# lst.extend(lst1)
# print(lst)

#To print last letter of last word in a list
# lst1=["Hello","bye","hehe"]
# print(lst1[-1][-1])

#To delete or remove from a list
# lst=["Hello","bye","hehe"]
# del(lst[0])  #del works based on index
# lst.remove("bye")  #This remove the first occurance of the string bye
# print(lst)

#Clear

# lst=["Hello","bye","hehe"]
# lst.clear()
# print(lst)


#Sorting
# lst=[1,2,4,9,3,5]
# lst.sort()  # this sorts in ascending order and the original list will get modified and insertion order will not be preserved
# lst.sort(reverse=True)   #this helps to sort in descending order
# print(lst)

   
   #to preserve the original insertion order use sorted function as it will return a new list
# lst=[1,1,2,4,9,3,5]
# res=sorted(lst)  #sorted helps to arrange in ascending order
# # print(res)
# # print(lst)
# res=list(reversed(res))
# print(res)

#index
# lst=[1,1,2,4,9,3,5]
# print(lst.index(1))

#pop
# lst=[1,1,2,4,9,3,5]
# print(lst.pop()) #it remove and return the last element
# print(lst.pop(3)) #it remove and return the element at index pos: 3

# print(lst)

# this is called interning
# lst=[10,[100]]
# lst2=lst   
# print(lst,lst2)
# print(id(lst),id(lst2))

# lst2.append(200)
# print(lst)  #here any changes in lst will also reflect in lst2 and vice versa i.e original list won't be preserved 

# In order to save the previous copy we assign a copy of one list to other
#shallow copy

# lst=[10,[100]]
# lst2=lst.copy()  
# print(lst,lst2)
# print(id(lst),id(lst2))  

# lst2[0]=20 #any change in one will not reflect on other 
# lst2[1].append(200)
# print(lst,lst2)

#Deep copy 
# import copy
# lst=[10,[100]]
# lst2=copy.deepcopy(lst)  #here both lst and lst2 are pointing to different objects i.e any changes in one will not reflect on other
# print(lst,lst2)
# lst2[0]=20
# lst2[1].append(200)
# print(lst,lst2)    

#employee management example
db=[]
while True:
    choice=int(input('''
                     1) Insert employees details
                     2) Update salary
                     3) Remove employee details
                     4) Search Employees
                     5) Show all Employees: 
                     6)Exit
                     '''))
    if(choice==1):
        lst=[]
        eid=int(input("enter id of employee "))
        name=input("Enter name of the employee ")
        sal=int(input("Enter salary of the employee "))
        lst=[eid,name,sal]
        db.append(lst)
    elif(choice==2):
        id=int(input("enter id whose salary you want to update "))
        for i in db:
            if(i[0]==id):
                sl=int(input("Enter the updated salary "))
                i[2]=sl
            else:
                print("No such employee exist with this eid ")
    elif(choice==3):
        rid=int(input("enter id whom you want to remove "))
        for i in db:
            if(i[0]==rid):
                db.remove(i)
            else:
                print("No such employee exist with this eid ")
    elif(choice==4):
        sid=int(input("enter id to search the employee "))
        for i in db:
            if(i[0]==sid):
                print(i)
            else:
                print("No such employee exist with this eid ")
    elif(choice==5):
        for i in db:
            print(i)
    elif(choice==6):
        break
    else: 
        print("Invalid choice")
        



