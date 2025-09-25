#def add(a,b):
#    return a+b
#print(add(5,34))
#
#
#def greet(name='guest'):
#    print('hello',name)
#greet()
#greet('manish')



#n=input('enter string: ')
#def fun(n):
#    print(n[::-1])
#fun(n)    23


#n=int(input("enter number: "))
#def fun(n):
#    if n%2==0:
#        print('its even no')
#    elif n%2!=0:
#        print('its not even no')
#    elif n==0:
#        print("its a whole number")
#    else:
#        print('error')        
#fun(n)


#n=input("enter name: ")
#def vow(n): 
#    vowels="aeiouAEIOU"
#    count=0
#    for char in n:
#        if char in vowels:
#            count+=1
#    return count
#print(vow(n))  

#n=int(input())
#a=0
#def fact(n):
#    a=n    
#    return lambda n:n*n-1
#    print(fact(n))            


#def square(x):
#    return x*x
#numbers=[1,2,3,4,5]
#squared=list[map(square,numbers)]
#print(squared)  

#def even(x):
#    return x%2==0
#numbers=[1,2,3,4,5,6,]
#even_num=list(filter(even,numbers))
#print(even_num)   


from functools import reduce
def add(x,y):
    return x+y
numbers=[1,2,3,4,5]    
sum_numbers=reduce(add,numbers)
print(sum_numbers)



