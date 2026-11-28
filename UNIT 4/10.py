f = open("data.txt", "w")
f.write("Hello Python Programming")
f.close()

f = open("data.txt", "r")
print("Current Position:", f.tell())

f.seek(6)
print("After seek:", f.tell())
print("Data:", f.read())

f.close()