import random
number=random.randint(1,100)
c=0
while True:
    n=int(input())
    if n==number:
        print("Correct guess!")
        break
    if n>number:
        print("wrong guess,the number is greater than actual value!")
    if n<number:
        print("wrong guess,the number is lesser than actual value")
    c=c+1
print("you have taken",c,"attempts to complete")