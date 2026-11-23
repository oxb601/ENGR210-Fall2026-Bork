import math


def golden_section_search(f, xl, xu, tol=1e-6):
    """
    Golden Section Search for finding the minimum of a unimodal function.

    Parameters
    ----------
    f : function
        Function to minimize
    xl : float
        Lower bound
    xu : float
        Upper bound
    tol : float
        Error tolerance

    Returns
    -------
    xopt : float
        Estimated location of minimum
    fopt : float
        Function value at minimum
    """

    R = (math.sqrt(5) - 1) / 2  # 0.6180339887

    h = xu - xl

    x1 = xl + R * h
    x2 = xu - R * h

    fx1 = f(x1)
    fx2 = f(x2)

    error = h
    iteration = 0

    print(f"{'Iter':<5}{'xl':<12}{'xu':<12}{'x1':<12}{'x2':<12}{'Error'}")

    while error > tol:

        print(
            f"{iteration:<5}"
            f"{xl:<12.6f}"
            f"{xu:<12.6f}"
            f"{x1:<12.6f}"
            f"{x2:<12.6f}"
            f"{error:.6e}"
        )

        if fx2 > fx1:

            # minimum is in [x2, xu]
            xl = x2

            x2 = x1
            fx2 = fx1

            h = h * R

            x1 = xl + R * h
            fx1 = f(x1)

        else:

            # minimum is in [xl, x1]
            xu = x1

            x1 = x2
            fx1 = fx2

            h = h * R

            x2 = xu - R * h
            fx2 = f(x2)

        error = h
        iteration += 1

    xopt = (xl + xu) / 2
    fopt = f(xopt)

    return xopt, fopt


# Example objective function
def f(x):
    return (x - 2) ** 2 + 1


# Main program
if __name__ == "__main__":

    xl = 0
    xu = 5
    tol = 1e-6

    xmin, fmin = golden_section_search(f, xl, xu, tol)

    print("\nResults")
    print("-------------------")
    print("Optimal x =", xmin)
    print("Minimum f(x) =", fmin)
    

# --------------------------------------------------
# Test Case: Parabola f(x) = ax^2 + bx + c
# Known optimum at x = -b/(2a)
# --------------------------------------------------

a = 2
b = -8
c = 5


def parabola(x):
    return a*x**2 + b*x + c


# Analytical solution
x_exact = -b / (2 * a)
f_exact = parabola(x_exact)

# Golden-section search solution
x_gss, f_gss = golden_section_search(
    parabola,
    xl=0,      # lower bound containing optimum
    xu=5,      # upper bound containing optimum
    tol=1e-6
)

print("\nPARABOLA TEST")
print("-" * 40)
print(f"Parabola: f(x) = {a}x² + ({b})x + ({c})")
print(f"Exact optimum x = {x_exact:.8f}")
print(f"Exact minimum f(x) = {f_exact:.8f}")
print()
print(f"Golden-Section optimum x = {x_gss:.8f}")
print(f"Golden-Section minimum f(x) = {f_gss:.8f}")
print()
print(f"Absolute error = {abs(x_exact - x_gss):.8e}")

# --------------------------------------------------
# Test Case: Sine Function
# f(x) = -sin(x)
# Known optimum at x = pi/2
# --------------------------------------------------

def sine_function(x):
    return -math.sin(x)


# Analytical solution
x_exact = math.pi / 2
f_exact = sine_function(x_exact)

# Golden-section search solution
x_gss, f_gss = golden_section_search(
    sine_function,
    xl=0,
    xu=math.pi,
    tol=1e-6
)

print("\nSINE FUNCTION TEST")
print("-" * 40)
print(f"Function: f(x) = -sin(x)")
print(f"Exact optimum x = {x_exact:.8f}")
print(f"Exact minimum f(x) = {f_exact:.8f}")
print()
print(f"Golden-Section optimum x = {x_gss:.8f}")
print(f"Golden-Section minimum f(x) = {f_gss:.8f}")
print()
print(f"Absolute error = {abs(x_exact - x_gss):.8e}")