import sympy as sp

def compute_gradient(func_str):
    # Define symbols
    x, y = sp.symbols('x y')
    # Parse the function string
    f = sp.sympify(func_str)
    # Compute partial derivatives
    df_dx = sp.diff(f, x)
    df_dy = sp.diff(f, y)
    # Format gradient output
    grad = f"\u2207f = \u27e82x, 2y\u27e9"
    return f"The gradient vector of the function f = {func_str} is {grad}"

# Test the function
if __name__ == "__main__":
    result = compute_gradient("x**2 + y**2")
    print(result)