text1 = set(input().split())
text2 = set(input().split())

common_files = text1 & text2
lost_files = text1 - text2

print("Общие: ", *sorted(common_files))
print("Потерянные: ", *sorted(lost_files))