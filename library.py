n=int(input("enter the number of library members"))
borrow=[0]*n
for i in range(n):
    borrow[i]=int(input("enter books borrowed by member"+str(i+1)+":"))

#calc avg
total=0
for i in range(n):
    total=total+borrow[i]
average=total/n
print("\n average books borrowed:",average)

#find highest and lowest borrow count
highest=borrow[0]
lowest=borrow[0]
for i in range(1,n):
    if borrow[i]>highest:
        highest=borrow[i]
    if borrow[i]<lowest:
        lowest=borrow[i]
print("highest borrow count:",highest)
print("lowest borrow count:",lowest)

#count members with zero borrowing
zero_count=0
for i in range(n):
    if borrow[i]==0:
        zero_count=zero_count+1
print("members who borrowed no books:",zero_count)

#most frequent borrow count
mode=borrow[0]
max_count=0
for i in range(n):
    count=0
    for j in range(n):
        if borrow[i]==borrow[j]:
            count=count+1
    if count>max_count:
        max_count=count
        mode=borrow[i]
print("most frequently borrowed count(mode):",mode)        

        

