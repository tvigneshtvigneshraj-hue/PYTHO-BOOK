import numbers


fruits=['apple','banana','mango']
print(fruits)     


#adding an elements
fruits.append('orange')
print(fruits) 


#remoing an element from list
fruits=['apple','banana','mango','grapes']
fruits.remove('banana')
print(fruits)


#changing an element
fruits[1]='grapes'
print(fruits)


#access element from a list
fruits=['apple','banana','mango','grpes','orange']
print(fruits[0])
print(fruits[-1])

   
#sort the list
numbers = [5,2,9,1,7]
numbers.sort()
print(numbers) 



fruits=input("enter your fruits")
if fruits in ['apple','mango','banana','grapes','orange',]:
    print("if the fruits is there")
else:
    print("if the fruits is not there")   
    
    
colours=('red','yellow','blue','green','black')
print(colours)

