def diff(start,end,num):
    divsum=0
    nondivsum=0
    for i in range(start,end+1):
        if i%num==0:
            divsum+=i
        else:
            nondivsum+=i
    diff=abs(divsum-nondivsum)
    return diff
start=int(input("Enter the start number: "))
end=int(input("Enter the end number: "))
num=int(input("Enter the number to check divisibility: "))
result=diff(start,end,num)
print("The difference between the sum of divisible and non-divisible numbers is:", result)