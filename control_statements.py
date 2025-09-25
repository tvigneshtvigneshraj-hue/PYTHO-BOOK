for i in range(1,7):
    print(i)

#loops=when want to repeat same lines of code mutiple time we use loops
count = 0 
while count<=10:
    print(count)
    count=count+1
    

    marks =78  
    if marks>90:
        print("grade A" )
    elif marks>80:
        print("grade B")
    elif marks>70:
        print("grade C")
    else:
        print("fail")
    print("The IF-ELIF-ELSE statement") 
print(f"A marks of (marks) gets a grade of(grade).")
print(f"A score of"+"str(marks)"+"gets a grade of"+"grade.\n")            
 
 
num=78
if num>0: 
    if num>25:
        if num>50:
            if num>75:
                print("The nested IF-ELSE statement")
                print(f"(num)is greaten than 75.\n") 
        else:   
           print("The nested IF- ELSE statement")
           print(f"(num) is not greaten than 75.\n")
    else:
        print("The nested IF-ELSE statement")
        print(f"(num) is not greaten than 50.\n")       
else:
    print("The nested IF-ELSE statement")
    print(f"(num) is not greaten than 25.\n")        
                                          