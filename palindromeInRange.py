firstNum = int(input())
lastNum = int(input())

for i in range (firstNum, lastNum+1):
    if str(i) == (str(i))[::-1]:
        print (i)
    else :
        continue
