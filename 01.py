#1
import array
num=array.array('i',[1,2,3,4,5])
print(num[0])
print(num[-1])
#2
print(num[2:6])
#3
print(num[-3])
#4
print(num[::2])
#5
import array
arr=array.array('i',[5,10,15,20,25,30])
print(arr[:4])
total=0
for num in arr:
    total+=num
print("sliced array")
print("sum",total)    
#6
import array
num=array.array('i',[1,2,3,4,5])
print(num[::-1]) 

   
