import matplotlib.pyplot as plt
months = ["Jan","Feb","Mar","Apr","May","Jun"]
rain = [20,30,50,35,80,46]
plt.bar(months,rain)
plt.xlabel("Months")
plt.ylabel("Rainfall (mm)")
plt.title("Monthly Rainfall Analysis")
plt.show()