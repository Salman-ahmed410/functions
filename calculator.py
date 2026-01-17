def add(p,q):
    return p + q
def substract(p,q):
   return p - q
def multiply(p,q):
    return p * q
def divide(p,q):
    return p/q
print("select the operation you want to do:")
print("a.add")
print("b.substract")
print("c.multiply")
print("d.divide")

choice = input("enter your choice a,b,c or d:")

num1 = int(input("give the first number: "))
num2 = int(input("give the second number: "))

p = num1
q = num2

if choice == 'a':
    print( p, "+", q, "=", add(p,q))
elif choice == 'b':
    print( p, "-", q, "=", substract(p,q))
elif choice == 'c':
    print( p, "*", q, "=", multiply(p,q))
elif choice == 'd':
    print( p, "/", q, "=", divide(p,q) )
else:
    print("invalid")    