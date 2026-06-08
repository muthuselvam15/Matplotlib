import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#Line Plot
A = [2,3,4,5,6,7]
B = [3,6,9,12,15,18]
plt.figure(figsize=(10,5))
plt.plot(A,B)
plt.xlabel('A')
plt.ylabel('B')
plt.title('Line Plot')
plt.show()

#Bar Chart
Employee = ['Ashok','Babin','Chrish','Dinesh','Elango']
Sales = [20000,30000,40000,50000,60000]
plt.figure(figsize=(10,5))
plt.bar(Employee, Sales, color='Green')
plt.xlabel('Employee')
plt.ylabel('Sales')
plt.title('Bar Chart')
plt.show()

#Scatter Plot
s = 250
x = np.random.rand(s)
y = np.random.rand(s)
colors = np.random.rand(s)
area = (100 * np.random.rand(s))**2
plt.figure(figsize=(10,5))
plt.scatter(x, y, s=area, c=colors, alpha=0.6)
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Scatter Plot')
plt.colorbar(label = 'Color Intensity')
plt.show()

#Histogram
data = np.random.randn(2000)
plt.figure(figsize=(10,5))
plt.hist(data, bins=30, color='blue', alpha=0.7)
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Histogram')
plt.grid(True,alpha=0.4)
plt.show()

#Pie Chart
labels = ['A', 'B', 'C', 'D']
sizes = [25, 15, 50,10]
colors = ['red', 'green', 'blue', 'yellow']
explode = (0.1, 0, 0, 0)
plt.figure(figsize=(10,5))
plt.pie(sizes, labels=labels, colors=colors, explode=explode, autopct='%1.1f%%', shadow=True, startangle=140)
plt.axis('equal')
plt.title('Pie Chart')
plt.show()
