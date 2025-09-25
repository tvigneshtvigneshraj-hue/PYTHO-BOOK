
#insert at specific index
import array
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
nums.insert(1,10)
print(nums)

#removing element
import array
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
nums.remove(10)
print(nums)

#remove element by index
del nums[0]
print(nums)

#basic operation on arrays
import array
nums=array.array('i',[1,2,3,5,4,6])
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))

