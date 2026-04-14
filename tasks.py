#Task 1
print("Welcome to DSE")

#Task 2
print("------Welcome to Calculator-------")
a=input("Enter the first value:")
b=input("Enter the second value:")
Addition=int(a)+int(b)
print("The Addition of",a,"and",b,"is",Addition)
Substraction=int(a)-int(b)
print("The Substraction of",a,"and",b,"is",Substraction)
Division=float(a)/float(b)
print("The Division of",a,"and",b,"is",Division)
Modulas=int(a)%int(b)
print("The Modulas of",a,"and",b,"is",Modulas)
Multiplication=int(a)*int(b)
print("The Multiplication of",a,"and",b,"is",Multiplication)
FloorDivision=int(a)//int(b)
print("The FloorDivision of",a,"and",b,"is",FloorDivision)
Exponential=int(a)**int(b)
print("The Exponential of",a,"and",b,"is",Exponential)

#TasK 3
#1
A=int(input("Enter the first value"))
B=int(input("Enter the second value"))
C=int(input("Enter the third value"))
v= (A+B+C)/3
print("Average",v)

#2
num=int(input('Enter the an integer'))
sum_digits=0
while num>0:
    sum_digits=sum_digits+num %10
    num//=10
    print('sum of digits',sum_digits)

#3
first=int(input('Enter the first value'))
second=int(input('Enter the second value'))
if(second%first==0):
    print('true')
else:
    print('false')

