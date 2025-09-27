#String functions
# s="hello world"
# a=s.upper()
# a=s.lower()
# a=s.title() #this capitalize first character of every word
# a=s.capitalize() #this capitalize first character the whole string
# a=s.swapcase() 
# print(s.count("l",1,3)) #help to cound the occurance of a string or a character

#String formatting
# name="james" 
# age=18
# print("Name is:",name ,"and age is ",age) #Method 1
# print("Name is %s and age is %d"%(name,age)) #Method 2
# print("Name is {} and age is {}".format(name,age)) #Method 3
# print("Name is {0} and age is {0}".format(name,age)) #This helps to place name is every place of {}
# print(f"Name is {name} and age is {age}") #Method 4

#String format function  (can be used to create tables)
# heading=["eid","name","salary","did","location"]
# lst=[101,"James",80000,10,"Noida"]
# print("{0:<10} {1:<20} {2:<10} {3:<10} {4:<20}".format(*heading)) #left justification.....here *will automatically unpack data in heading 
# #list and put first element in zero index and so and so forth
# print("-"*65)
# print("{0:<10} {1:<20} {2:<10} {3:<10} {4:<20}".format(*lst))
# print("-"*65)
# #for right alignment use > and for center aligment use ^


#Strin functions

# st='1000$'
# print(st.center(40,'*'))  #center justification
# print(st.ljust(40,'*'))   #left justification
# print(st.rjust(40,'*'))   #right justification


#Encoding function
# st='python'
# print(st.encode(encoding='Ascii', errors='strict')) #this strict will make sure only the values that has ascii values is converted else error

# st='pyth'+'\u229a'+'n'
# print(st.encode(encoding='Ascii', errors='ignore')) #this will convert to ascii upto which it can 
# print(st.encode(encoding='Ascii', errors='replace')) #this will make ? to the place where it cannot convert
# print(st.encode(encoding='Ascii', errors='namereplace')) #this will give name of the place where it cannot convert

# con=st.encode(encoding="utf-8",errors="namereplace") #this will encode using utf-8 scheme
# print(con)
# dcode= con.decode("utf") #this will decode con
# print(dcode)



# import hashlib
# name="James"
# encname=hashlib.md5(name.encode())  #md5 encryption function/
# print(encname.hexdigest())


#endswith and startswith
# arr=["http:\\www.iitk.ac.in",
#      "http:\\www.rcplindia.in",
#      "http:\\www.google.com",
#      ]
# for url in arr:
#     if url.endswith("com"):   #this will help to print all the urls that end with com
#         print(url)
#     elif url.startswith("http"): #print all the urls that startswith http
#         print(url)


#replae function
# st="Welcome the world of string"
# st=st.replace(" ","\t")  #this will help to replace space between words with tab space
# print(st)


#masking function
# st="Python is a high level programming language"
# src="aeiou" #we will replace vowels
# dst="12345" #by 12345 respectivel
# ttab=str.maketrans(src,dst)  #this is a mapping table that maps what value is to be hidden by what
# print(ttab)
# print(st.translate(ttab)) #masked string


# import string
# st="python is a high level programming language"
# # st1="abcdefghijklmnopqrstuvwxyz"   #insted of writing this we can import a module string and then use it 
# st1=string.ascii_lowercase
# st2=st1[::-1]
# ttab=str.maketrans(st1,st2)  #mapping table e.g a mapped to z and z mapped to a
# stext=st.translate(ttab) #encoding
# print(st,stext,sep="\n")
# decodestr=stext.translate(ttab)
# print(decodestr,sep="\n")


#split and join function
# st="neena,blake,king,smith"
# a=st.split(",") #this will convert string to list
# print(a)
# print(",".join(a)) #this will again join the list into a string


#lstrip: to remove sequence of character from beginning
#rstrip: to remove from end

# p=" Hello@123\n"
# print(p.rstrip("\n")) # remove \n from 
# print(p.lstrip())



#Map function (apply a common function on a collection)

# num1,num2=map(int,input("Enter 2 numbers separated by space").split(" "))
# print(num1+num2)


#Method chaining (applying multiple functions )
st="hello".upper().count("L")
print(st)