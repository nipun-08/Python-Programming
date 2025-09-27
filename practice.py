
str=input()
src="aeiouAEIOU" #we will replace vowels
dst="eiouaEIOUA" #by 12345 respectivel
ttab=str.maketrans(src,dst)  #this is a mapping table that maps what value is to be hidden by what
print(ttab)
print(str.translate(ttab)) #masked string
