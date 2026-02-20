array = list(map(int, input().split()))
visited = set()

for x in array:
    if x not in visited:
        print(array.count(x), end=" ")
        visited.add(x)