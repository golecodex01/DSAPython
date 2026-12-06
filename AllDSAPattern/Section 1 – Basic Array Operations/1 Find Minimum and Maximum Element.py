data=[]
n=int(input("Enter Number of Elements of Array : "))
for i in range(0,n):
    num=int(input("Enter Element  : "))
    data.append(num)

min=data[0]
max=data[0]
for i in data:
    if i>max:
        max=i
    if min>i:
        min=i
print("Maximum Element : ",max)
print("Minimum Element : ",min)
