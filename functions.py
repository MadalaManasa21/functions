'''
block of code
run when it called
reusability
'''
def add(a,b):#function definition
    return a+b#function body
print(add(1,2))#function call
def func(a,b,c):
    print("this is function",a,b,c)
#func(1,2,3)
'''
orbitary function
'''
#def func(*a):
#    print("this  is function",a)
#func(1,2,3)
def outer():
    print("outer function")
    def inner():
             print("inner function")
    inner()
outer()
