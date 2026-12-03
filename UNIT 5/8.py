import matplotlib.pyplot as plt

students = ['AJ', 'AKASHAY', 'JOHN', 'Naf', 'Karanan']
marks = [85, 90, 75, 95, 80]

plt.figure(figsize=(6, 4))
plt.plot(students, marks, marker='o', color='blue')
plt.title("Line Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

plt.figure(figsize=(6, 4))
plt.bar(students, marks, color='green')
plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

plt.figure(figsize=(6, 4))
plt.hist(marks, bins=5, color='orange', edgecolor='black')
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(6, 6))
plt.pie(marks, labels=students, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()
