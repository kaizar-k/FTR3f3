import matplotlib.pyplot as plt

# Read the data
file = open("pointer_state_data.txt")
data = file.read().strip()
file.close()

N = len(data)
print("N =", N)

# Count each direction
up = data.count("U")
right = data.count("R")
down = data.count("D")
left = data.count("L")

print("Up:", up)
print("Right:", right)
print("Down:", down)
print("Left:", left)

# Plot the histogram
directions = ["Up", "Right", "Down", "Left"]
counts = [up, right, down, left]

plt.bar(directions, counts)
plt.axhline(N / 4, color="red", linestyle="--", label="Expected if uniform")
plt.xlabel("Direction")
plt.ylabel("Count")
plt.title("Counts of each direction")
plt.legend(loc="lower right")
plt.savefig("histogram.png")
plt.show()