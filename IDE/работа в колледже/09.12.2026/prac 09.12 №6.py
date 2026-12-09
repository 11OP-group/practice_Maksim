all_staff  =set(range(11))

text1 = set(map(int,input().split()))
text2 = set(map(int,input().split()))
text3 = set(map(int,input().split()))

ghost = all_staff - (text1 | text2 | text3)

print(*sorted(ghost))