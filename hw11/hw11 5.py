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

l=400.0
e=52000.0
i=32000.0
w=4.0

def deflection(x):
    return (w/(48*e*i))*(2*x**4-3*l*x**3+l**3*x)

def obj(x):
    return -deflection(x)

x_max,neg_y_max=golden_section_search(obj,xl=0.0,xu=l,tol=1e-6)

y_max=deflection(x_max)

print("\nBEAM DEFLECTION PROBLEM")
print("-" * 40)
print(f"Location of maximum deflection = {x_max:.6f} cm")
print(f"Maximum deflection             = {y_max:.6f} cm")



