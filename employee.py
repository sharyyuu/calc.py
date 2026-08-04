empid=[]
n=int(input("enter the number of employee id:"))
for i in range(n):
    empid.append(int(input("enter employee id:")))
a=int(input("enter the number of id to be searched")) 
flag=0   
for i in range(a):
    if empid[i]==a:
        print("employee id found at position",i+1)
        flag=1
        break
if flag==0:
    print("employee id not found")    

