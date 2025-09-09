import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
sizes =[20,20,30,30,5]
labels = ['A','B','C','D','E']
plt.pie(sizes,labels=labels, autopct='%1.1f%%', startangle=90)
plt.title("piechart")
plt.show()