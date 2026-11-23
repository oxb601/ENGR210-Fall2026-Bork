import math


def golden_section_search(f, xl, xu, tol=1e-6):
    """
    Golden Section Search for finding the minimum of a function.
    """

    R = (math.sqrt(5) - 1) / 2

    h = xu - xl

    x1 = xl + R * h
    x2 = xu - R * h

    fx1 = f(x1)
    fx2 = f(x2)

    error = h

    while error > tol:

        if fx2 > fx1:

            xl = x2

            x2 = x1
            fx2 = fx1

            h = h * R

            x1 = xl + R * h
            fx1 = f(x1)

        else:

            xu = x1

            x1 = x2
            fx1 = fx2

            h = h * R

            x2 = xu - R * h
            fx2 = f(x2)

        error = h

    xopt = (xl + xu) / 2
    fopt = f(xopt)

    return xopt, fopt


K = 2.0
B0 = 100.0


def equilibrium_C(A0):

    low = 0.0
    high = min(A0 / 2.0, B0) - 1e-9

    def g(C):
        return C / ((A0 - 2 * C) ** 2 * (B0 - C)) - K

    for _ in range(100):

        mid = (low + high) / 2

        if g(low) * g(mid) <= 0:
            high = mid
        else:
            low = mid

    return (low + high) / 2


def objective(A0):

    C = equilibrium_C(A0)

    profit = 10 * C - A0

    return -profit

a0_opt, neg_profit = golden_section_search(objective, xl=0.1, xu=200.0, tol=1e-3)

c_opt = equilibrium_C(a0_opt)
profit_opt = 10 * c_opt - a0_opt

print("\nREACTION OPTIMIZATION")
print("-" * 40)
print(f"Optimal A0      = {a0_opt:.6f} M")
print(f"Equilibrium C   = {c_opt:.6f} M")
print(f"Maximum Profit  = ${profit_opt:.6f}")
print(f"Nearest mM A0   = {round(a0_opt * 1000)} mM")