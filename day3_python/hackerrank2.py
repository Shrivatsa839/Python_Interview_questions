#In a small village, the townsfolk discovered a number N written on an ancient scroll. They believe that to unlock its secrets, they must reduce the number N to a single digit by summing its digits repeatedly. Your task is to help the townsfolk unlock the scroll by returning an integer value representing the reduced single digit of the number N.
num=int(input("Enter a number: "))
while num>9:
    sum=0
    while num!=0:
        sum+=num%10
        num//=10
    num=sum
print(num)
