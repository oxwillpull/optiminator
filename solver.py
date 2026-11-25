import tkinter as tk
import numpy as np
from numpy import dtypes
from scipy.optimize import linprog
import matplotlib.pyplot as plt

def solver_lp(mode, cc, constraints_data, min_bound, max_bound):
    c = np.array(cc, dtype=float)
    if mode == "Maximize":
        c = -c

    A_ub, b_ub = [], []
    A_eq, b_eq = [], []

    for cx, cy, cz, sign, cb in constraints_data:
        if sign == "<=":
            A_ub.append([cx, cy, cz])
            b_ub.append(cb)
        elif sign == ">=":
            A_ub.append([-cx, -cy, -cz])
            b_ub.append(-cb)
        elif sign == "=":
            A_eq.append([cx, cy, cz])
            b_eq.append(cb)

    # combine mix(x,y,z)/max(x,y,z)
    bounds = list(zip(min_bound, max_bound))

    calculate = linprog(c,
                        A_ub=np.array(A_ub) if A_ub else None,
                        b_ub=np.array(b_ub) if b_ub else None,
                        A_eq=np.array(A_eq) if A_eq else None,
                        b_eq=np.array(b_eq) if b_eq else None,
                        bounds=bounds)

    if not calculate.success:
        return {"success": False, "message": calculate.message}

    optimal_z = -calculate.fun if mode == "Maximize" else calculate.fun

    return {"success": True, "x": calculate.x[0],
            "y": calculate.x[1], "z": calculate.x[2],
            "optimal_z": optimal_z}