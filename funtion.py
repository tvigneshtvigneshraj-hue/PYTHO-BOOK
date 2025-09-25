def greet_user(name):
    print("hello,",name)
#calling function with argument
greet_user("hero")

#arguments are passed in order
def add (a,b):
  print("sum is:",a+b)
add(2,12)
#key word arguments
def introduce(name,age):
  print(f"my name is (name) and iam (age) year old.")
introduce(age=29,name="hero")
#default arguments
def greet(name="guest"):
    print("hello,",name)
greet()
greet("ram")

    