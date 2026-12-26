# Perceptron for AND function (bipolar inputs and targets)

# Dataset: each row is one input pair (x1, x2)
X = [[1, 1], [1, -1], [-1, 1], [-1, -1]]

# Target (correct answer) for each row
T = [1, -1, -1, -1]

# Step 1: Initialize all weights and bias = 0
w1 = 0
w2 = 0
b = 0
alpha = 1

# Activation function
def activation(y_in):
    if y_in > 0:
        return 1
    elif y_in < 0:
        return -1
    else:
        return 0


iteration = 1

while True:
    print("Iteration", iteration)
    print("x1 x2 t y_in y dw1 dw2 db w1 w2 b")

    changed = False

    for i in range(len(X)):
        x1, x2 = X[i]
        t = T[i]

        # Step 2: Calculate net input
        y_in = x1 * w1 + x2 * w2 + b

        # Step 3: Apply activation function
        y = activation(y_in)

        # Step 4: Update weights if output is incorrect
        if y != t:
            dw1 = alpha * t * x1
            dw2 = alpha * t * x2
            db = alpha * t

            changed = True

        else:
            dw1 = dw2 = db = 0

        w1 = w1 + dw1
        w2 = w2 + dw2
        b = b + db

        # Print one row of the iteration table
        print(f"{x1:2} {x2:3} {t:3} {y_in:5} {y:3} {dw1:4} {dw2:3} {db:3} {w1:4} {w2:3} {b:3}")

    # Step 5: Stop when a full iteration makes no weight change
    if not changed:
        break

    iteration += 1
    print()

# Print the learned weights
print("\nFinal weights: w1 =", w1, ", w2 =", w2, ", b =", b)

# Test the trained perceptron on all 4 inputs
for x1, x2 in X:
    y = activation(x1 * w1 + x2 * w2 + b)
    print(x1, "AND", x2, "=", y)