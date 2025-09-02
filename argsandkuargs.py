# *args
def add(*numbers):
    c=0
    print(numbers[0])
    for i in numbers:
        c += i
    print(f"Sum of {c} ")

add(1,1)
add(1,2,3,4,5,6)
add(2,5,3,6,4,56,6)
      
# **kuargs
def collage(**kwargs):
    for key,value in kwargs.items():
        print(key,value)
collage(name="Yogee",age=32,city="Tumkur")
collage(name="Yogesh",age=32,city="Tumkur",hobby="Coding")  

# *args and **kwargs
def collage(*args,**kwargs):
    for key,value in kwargs.items():
        print(key,value)
        print(args)
collage(1,2,name="Yogee",age=32,city="Tumkur")
collage(1,2,3,name="Yogesh",age=32,city="Tumkur",hobby="Coding")  
