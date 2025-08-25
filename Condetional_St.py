is_distinction = True
if is_distinction:
    print("You have got distinction")

is_walking = False
if is_walking:
    print("Yes")
else:
    print("No")

distinction = False
is_pass = True
if distinction:
    print("you win")
elif is_pass:
    print("You pass")
else:
    print("try again")

print("Problem 1")
a=10
b=2
if a>b:
    print("yes")
else:
    print("no")

print("-----------")
print("problem 2")
a1=10
b1=20
if a1>b1:
    print("a1 is greater")
elif a1<b1:
    print("b1 is greater")
else:
    print("a1 is equal to b1")

print("-----------")
temperature = float(input("Enter the Temperature(incelsius) "))
print(temperature)

print("----------")
temp = float(input("Enter the temperature(incelsius) "))
if temp>20:
    print("wear normal shirt")
elif temp>40:
    print("wear cotton shirt")
else:
    print("wear sweater")

print("----------")
i=12
j=22
k=14
if i>j:
    if i>k:
        print("i is greater")
    else:
        print("k is greater")
else:
    print("j is greater")

print(2*3)

print("---------")
for i in range(11):
    print(5*i)

print("-----------")
num = int(input("Enter the number>> "))
for i in range(11):
    print(num*i)

print("--------")
num1 = int(input("Enter the number>> "))
for i in range(11):
    print(num1*i)
    for i in range(num):
        print(f"The number{num}times")      