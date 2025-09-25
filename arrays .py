#create integer array
import array 
numbers=array.array('i',[1,2,3,4,5])
print(numbers)

#create float array
import array
floats=array.array('f',[1.1,2.2,3.3])
print(float)

#accessing elements
import array
nums=array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])
print(nums[::-1])

#slicing array
import array
nums=array.array('i',[10,20,30,40])
print(nums[1:4])
print(nums[::-1])

#adding elements
import array
nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)
