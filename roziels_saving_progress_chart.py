import matplotlib.pyplot as plt

weeks = ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5']
savings = [50, 75, 100, 135, 170]

plt.plot(weeks, savings)
plt.show()

plt.plot(weeks, savings)
plt.title('Roziels Savings Progress Chart')
plt.xlabel('Week')
plt.ylabel('Savings Amount')
plt.grid(True)
plt.ylim(0, 220)
plt.show()

plt.plot(weeks, savings, color='gold', marker='o',
         linestyle='dashed', linewidth=3)

plt.title('My Savings Progress Chart')
plt.xlabel('Week')
plt.ylabel('Savings Amount')
plt.grid(True)
plt.ylim(0, 220)
plt.show()

plt.bar(weeks, savings, color='green')

plt.title('My Savings Bar Chart')
plt.xlabel('Week')
plt.ylabel('Savings Amount')
plt.ylim(0, 220)
plt.show()