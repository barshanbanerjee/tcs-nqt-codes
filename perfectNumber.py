num = int(input())
divlist = []
for i in range(1, num):
    if num %i == 0:
        divlist.append(i)

res = (sum(divlist))
if res == num:
    print("Perfect Number")
else :
    print("Not Perfect Number")

