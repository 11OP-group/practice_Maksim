text1 = set(input().split())
text2 = set(input().split())
text3 = set(input().split())

common_files = (text1 | text2 | text3) - (text1 & text2 & text3)

print(*sorted(common_files))