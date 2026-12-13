
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# PART 1: GENERATE DATA
# ============================================================

np.random.seed(42)

x = np.linspace(0, 10, 100)

true_w = 3
true_b = 2

noise = np.random.normal(0, 2, size=100)

y = true_w * x + true_b + noise


# ============================================================
# PART 2: INITIALIZE PARAMETERS
# ============================================================

w = 0.0
b = 0.0

learning_rate = 0.1
epochs = 1000

n = len(x)

loss_history = []


# ============================================================
# PART 3: GRADIENT DESCENT
# ============================================================

for epoch in range(epochs):

    # Make predictions
    y_pred = w * x + b

    # Calculate Mean Squared Error
    loss = np.mean((y_pred - y) ** 2)

    loss_history.append(loss)

    # Calculate gradients
    dw = (2 / n) * np.sum(x * (y_pred - y))
    db = (2 / n) * np.sum(y_pred - y)

    # Update weight and bias
    w = w - learning_rate * dw
    b = b - learning_rate * db

    # Display progress
    if epoch % 100 == 0:
        print(
            f"Epoch: {epoch}, "
            f"Loss: {loss:.4f}, "
            f"w: {w:.4f}, "
            f"b: {b:.4f}"
        )


# ============================================================
# PART 4: FINAL RESULTS
# ============================================================

print("\n--- GRADIENT DESCENT RESULTS ---")

print("Learned weight:", w)
print("Learned bias:", b)

print("Actual weight:", true_w)
print("Actual bias:", true_b)


# ============================================================
# PART 5: COMPARE WITH NUMPY POLYFIT
# ============================================================

poly_w, poly_b = np.polyfit(x, y, 1)

print("\n--- NUMPY POLYFIT RESULTS ---")

print("Polyfit weight:", poly_w)
print("Polyfit bias:", poly_b)


# ============================================================
# PART 6: PLOT FALLING LOSS
# ============================================================

plt.figure(figsize=(8, 5))

plt.plot(loss_history)

plt.xlabel("Epoch")
plt.ylabel("Mean Squared Error")
plt.title("Gradient Descent - Loss Over Time")

plt.grid(True)
plt.show()


# ============================================================
# PART 7: PLOT DATA AND LEARNED LINE
# ============================================================

plt.figure(figsize=(8, 5))

plt.scatter(x, y, label="Actual noisy data")

plt.plot(
    x,
    w * x + b,
    label="Gradient Descent"
)

plt.plot(
    x,
    poly_w * x + poly_b,
    label="NumPy Polyfit",
    linestyle="--"
)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression Comparison")

plt.legend()
plt.grid(True)
plt.show()
