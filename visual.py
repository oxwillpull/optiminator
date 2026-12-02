import numpy as np
from matplotlib.figure import Figure

def create_graph(constraints_data, result):
    # size and axes
    fig = Figure(figsize=(6, 4), dpi=100)
    ax = fig.add_subplot(111)

    opt_x = result["x"]
    opt_y = result["y"]

    x_max = max(opt_x * 1.5, 10)
    y_max = max(opt_y * 1.5, 10)
    x= np.linspace(0, x_max, 400)

    # draw cx*x+cy*y = cb
    for i,(cx, cy, cz, sign, cb) in enumerate(constraints_data, start=1):
        label = f"C{i}: {cx:g}x+{cy:g}y {sign} {cb:g}"

        if cy != 0:
            y = (cb - cx * x)/cy
            ax.plot(x, y, label=label)

        elif cx != 0:
            ax.axvline(cb / cx, label=label)

        #optim
    ax.scatter([opt_x], [opt_y], color="red", s=60, zorder=5, label=f"Optim {opt_x:.2f} / {opt_y:.2f}")
    ax.set_xlim(0, x_max)
    ax.set_ylim(0, y_max)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.grid(True, linestyle="--",alpha=0.5, color="black")
    ax.legend()

    fig.tight_layout()
    return fig
