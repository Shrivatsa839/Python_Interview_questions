#Tom is a maths teacher who is teaching geometric progression in his class. He starts with a sequence where the first term is A₁ and the common ratio is R.Each subsequent term in the sequence is obtained by multiplying the previous term by R.Your task is to find and return an integer array denoting the series till the largest term in the sequence that is less than or equal to an upper limit Z.
a = int(input("Enter the first term of the series: "))
r= int(input("Enter the common ratio: "))
z= int(input("Enter the upper limit: "))

li=[]
while a<=z:
    li.append(a)
    a=a*r
print("{",end="")
for i in range(0,len(li)):
    print(li[i],end="")
    if i!=len(li)-1:
        print(",",end="")
print("}",end="")