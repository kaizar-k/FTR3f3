from s2_binomial_tail import binom_tail

# Read the data
file = open("pointer_state_data.txt")
data = file.read().strip()
file.close()

N = len(data)

# Counting each direction with data.count is simpler
up = data.count("U")
right = data.count("R")
down = data.count("D")
left = data.count("L")

# Tail value for each count, assuming each count is B(N, 1/4)
T_up = binom_tail(up, N, 1/4)
T_right = binom_tail(right, N, 1/4)
T_down = binom_tail(down, N, 1/4)
T_left = binom_tail(left, N, 1/4)

print("N =", N)
print("Up:   ", up, "  T =", T_up)
print("Right:", right, "  T =", T_right)
print("Down: ", down, "  T =", T_down)
print("Left: ", left, "  T =", T_left)

# Test
smallest = min(T_up, T_right, T_down, T_left)
t = 0.05
threshold = t / 4

print("Smallest T =", smallest)
print("Threshold t/4 =", threshold)

if smallest <= threshold:
    print("Reject IID uniform")
else:
    print("Cannot reject IID uniform")