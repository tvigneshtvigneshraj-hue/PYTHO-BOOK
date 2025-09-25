#1
n1 =int(input("enter a value"))
n2 =int(input("enter b value"))
def mul_number(a,b):
   return a * b
result=mul_number,
print(result)   
#2
num=int(input("enter a num"))
def check_even_or_odd(num):  
 if num %2==0:
    print("even number")
 else:
    print("odd number")
#3
n1= int(input("enter number"))
def factorial(n):
   result=1
   for i in range (1,n+1):
      result*=i
   return result
print(factorial(n1))
#4
n1=int(input("enter first number"))
n2=int(input("enter secunt number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
   if a>b and a>c:
      return a
   elif b>a and b>c:
      return b
   else:
      print(largest_of_three(n1,n2,n3))
#5
str=("enter string")
def reverse_string(s):
   return s[::-1]
print("reverse_string")        
#6
word=input("enter your name")  
def count_vowels(word):
 count_vowels="aeiouAEIOU"
 count=0
for char in word:
   if char in count_vowels:
      count+=1 
 
print(count_vowels(word))
          
          