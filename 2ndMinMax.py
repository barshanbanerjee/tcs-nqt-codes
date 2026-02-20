arr = list(map(int, input().split()))
arr=sorted(set(arr));
if len(arr)<2:
    print(arr[0]);
else:
    print(arr[1]);
    print(arr[-2]);