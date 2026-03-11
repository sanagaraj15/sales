import matplotlib.pyplot as plt
import numpy as np

months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

sales = [12000,15000,18000,22000,20000,24000,
         26000,25000,27000,30000,32000,35000]


plt.figure()
plt.plot(months,sales,marker="o")

plt.annotate("Highest Sales",
             xy=("Dec",35000),
             xytext=("Oct",30000),
             arrowprops=dict(facecolor="yellow"))

plt.xlabel("Months")
plt.ylabel("Sales Amount")
plt.title("Monthly Sales Trend")

plt.show()


plt.figure()
plt.bar(months,sales)

plt.xlabel("Months")
plt.ylabel("Sales Amount")
plt.title("Monthly Sales Bar Chart")

plt.show()


plt.figure()
plt.pie(sales,labels=months,autopct="%1.1f%%")

plt.title("Monthly Sales Distribution")

plt.show()


data=np.random.normal(25000,5000,200)

plt.figure()
plt.hist(data,bins=15)

plt.title("Sales Histogram")

plt.show()


plt.figure()
plt.scatter(months,sales)

plt.title("Sales Scatter Plot")

plt.show()


plt.figure()
plt.fill_between(months,sales)

plt.title("Sales Area Chart")

plt.show()


plt.figure()
plt.step(months,sales)

plt.title("Sales Step Chart")

plt.show()


plt.figure()
plt.stem(range(len(sales)),sales)

plt.title("Sales Stem Plot")

plt.show()


plt.figure()
plt.boxplot(sales)

plt.title("Sales Box Plot")

plt.show()


plt.figure()
plt.barh(months,sales)

plt.title("Sales Horizontal Bar Chart")

plt.show()