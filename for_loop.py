print("problem1")
heros_list = ["Apple","Mango","Bannana"]
for x in heros_list:
    print(x)

# use break
print("problem2")
fruit = ["mango","apple","bannana","pomogranate","graps"]
for x in fruit:
    print(x)
    if x=="bannana":
        break

# continue
print("problem3")
fruits = ["grapes","apple","mango"]
for i in fruits:
  if i=="apple":
        continue
  print(i)

print("problem4")
for x in range(30):
    print(x)

print("problem5")
for x in range(18,35):
    print(x)

print("problem6")
for x in range(6):
    print(x)
else:
    print("Finally Finished!")

print("---------")
for i in range(10):
    print("Hello World!")

print("--------")
my_list = [1,20,32,54] 
for i in my_list:
    print(i)

print("***********")
my_list1 = [2,2,2,9,9]
for i in my_list1:
    print("*"*i)

print("--------")
for num in range(20):
    if num%3==0:
        print(num)
    elif num==17:
        break