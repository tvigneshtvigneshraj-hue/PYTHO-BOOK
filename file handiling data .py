# writting data to a file
f=open("data.trxt","w")
f.write ("hello,python\n")
f.close()
#writes a list of string to the file
f.writelines
f=open("data.txt","w")
f.writelines(["line 1\n","line2\n","line3\n"])
f.close()
#read()
f=open("data.txt","r")
print(f.read())#read entire file
print(f.read(5))#reads first 5 charactes
f.close()
f.close()
#read line
f=open("data.txt","r")
print(f.read())#first line
print(f.read())#second line
#read line
f=open("data.txt","r")
line=f.readlines()
print(line)

f .close()
# random access file operations
f=open("data.txt","r")
print(f.read(5)) #reads first 5 characters
print("pointer at :",f.tell()) #shows cposition
f.seek(0) #moves pointer to beginning
print(f.read(5)) #reads again from start
f.close()
