text = set(input().split())
incoming = input().split()

for id in incoming:
    if id in text:
        print("OK")
    else:
        print("ADDED")
        text.add(id)