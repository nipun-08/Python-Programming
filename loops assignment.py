
# Q1. WAP to print all natural numbers from 1 to n using while loop.
# n=int(input("Enter the number: "))
# i=1
# while(i<=n):
#     print(i,end=" ")
#     i+=1

#Q2. All natural no. in reverse from n to 1 using while loop
 
# n=int(input("Enter the number:"))
# while(n>=1):
#     print(n,end=" ")
#     n-=1


#Q3. print all even numbers betwen 1 to 100- using while loop.

# i=1
# while(i<=100):
#     if(i%2==0):
#         print(i,end=" ")
#         i+=1
#     i+=1

#Q4. Sum of all natural numbers b/w 1 to n
# n=int(input("Enter the number: "))
# sum=0
# for i in range(1,n+1,1):
#     sum+=i
# print("Sum is: ",sum)

#Q5. sum of all even numbers b/w 1 to n.

# n=int(input("Enter the number: "))
# sum=0
# for i in range(0,n+1,2):
#     sum+=i
# print("sum is: ",sum)


#Q6. Multiplication table of any number

# n=int(input("Enter the number to find table of: "))
# i=1
# while(i<=10):
#     print(n,"x",i,"=",n*i)
#     i+=1

#Q7. count a number of digits in a number
# a=int(input("Enter the number"))
# count=0
# while(a>0):
#     a=a//10
#     count+=1
# print(count)


#Q8. WAP to find first and last digit of a number
# n=int(input("Enter the number"))
# rev=0
# ld=n%10
# while(n>0):
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# fd=rev%10
# print("First digit is: ",fd, " and last digit is: ",ld)


#Q9 Sum of first and last digit of a number
# n=int(input("Enter the number"))
# rev=0
# ld=n%10
# while(n>0):
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# fd=rev%10
# print("Sum of first and last digit is", ld+fd)

#Q10 Product of digits of number
# n=int(input("Enter the number"))
# product=1
# while(n>0):
#     i=n%10
#     product=i*product
#     n=n//10
# print(product)


#Q11 Number and it's reverse
# n=int(input("Enter the number"))
# rev=0
# while(n>0):
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print("Reverse of a number is : ",rev)

#Q12. check if a no. is palindrome or not
# orig=int(input("Enter the number"))
# n=orig
# rev=0
# while(n>0):
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)
# if(orig==rev):
#     print("Number is a palindrome")
# else: 
#     print("It is not a palindrome")

#Q13 WAP to print the folllowing pattern:
# 1   3   5   9...till 100

# for i in range (1,101,2):
#     print(i,end="    ")


#Q14 power of a number using for loop
