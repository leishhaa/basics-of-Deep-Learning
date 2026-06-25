import numpy as np
y_true = np.array([1, 0, 1])
y_pred = np.array([0.8, 0.2, 0.7])
mse = np.mean((y_true - y_pred) ** 2)
mae = np.mean(np.abs(y_true - y_pred))
print("MSE:", mse)
print("MAE:", mae)
