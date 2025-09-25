f=open("data.txt","r")
print(f.read(5)) #reads first 5 characters
print("pointer at :",f.tell()) #shows cposition
f.seek(0) #moves pointer to beginning
print(f.read(5)) #reads again from start
f.close()