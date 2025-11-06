# 🧮 Import Libraries
from sympy import Symbol, lambdify
import matplotlib.pyplot as plt
import numpy as np

# 🔧 Define Symbol
x = Symbol('x')

# ⚙️ Gradient Descent Function
def gradient_descent(function, start, learn_rate, n_iter=10000, tolerance=1e-06, step_size=1):
    gradient = lambdify(x, function.diff(x))   # Derivative function
    function = lambdify(x, function)           # Convert symbolic to numeric function
    points = [start]
    iters = 0  # iteration counter
    
    # Perform Gradient Descent iterations
    while step_size > tolerance and iters < n_iter:
        prev_x = start
        start = start - learn_rate * gradient(prev_x)
        step_size = abs(start - prev_x)
        iters += 1
        points.append(start)
    
    print("The local minimum occurs at", start)
    
    # 📉 Plotting
    x_ = np.linspace(-7, 5, 100)
    y = function(x_)

    # Set up axes
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(1, 1, 1)
    ax.spines['left'].set_position('center')
    ax.spines['bottom'].set_position('zero')
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.xaxis.set_ticks_position('bottom')
    ax.yaxis.set_ticks_position('left')

    # Plot function and path
    plt.plot(x_, y, 'r', label='Function')
    plt.plot(points, function(np.array(points)), '-o', label='Gradient Steps')

    plt.title('Gradient Descent Visualization')
    plt.legend()
    plt.show()

# 🧠 Define the function to minimize
function = (x + 5)**2

# 🚀 Run Gradient Descent
gradient_descent(function=function, start=3.0, learn_rate=0.2, n_iter=50)
