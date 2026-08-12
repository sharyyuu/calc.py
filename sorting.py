#bubble sort
arr=[8,9,4,5,6]
n=len(arr)
for i in range(n):
    for j in range(0,n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print("bubble sort:",arr)

#selection sort
arr=[8,9,4,5,6]
n=len(arr)
for i in range(n):
    si=i
    for j in range(i+1,n):
        if arr[j]<arr[si]:
            si=j
    arr[i],arr[si]=arr[si],arr[i]
print("selection sort:",arr)            