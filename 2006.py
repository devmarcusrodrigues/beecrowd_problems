T=int(input())
A, B, C, D, E = map(int, input().split(" "))
i = 0
for x in (A, B, C, D, E):
    if T == x:
        i+=1
print(i)