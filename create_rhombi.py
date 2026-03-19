import math, sys
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import PatchCollection


def vec(angle_rad, length=1.0):
    return (length * math.cos(angle_rad), length * math.sin(angle_rad))


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def rhombus_vertices(base, a, b):
    p0 = base
    p1 = add(base, a)
    p2 = add(add(base, a), b)
    p3 = add(base, b)
    return [p0, p1, p2, p3]


def polygon_centroid(poly):
    x = sum(p[0] for p in poly) / len(poly)
    y = sum(p[1] for p in poly) / len(poly)
    return (x, y)


def acute_angle_between(a, b):
    dot = a[0] * b[0] + a[1] * b[1]
    na = math.hypot(a[0], a[1])
    nb = math.hypot(b[0], b[1])
    cos_theta = max(-1.0, min(1.0, dot / (na * nb)))
    theta = math.degrees(math.acos(cos_theta))
    return min(theta, 180.0 - theta)


def valid_n(n):
    return n >= 3 and 180 % n == 0


def generate_flower_rhombi(n, side_length=1.0, max_ring=None):
    """
    Generate rhombi based on equally spaced unit vectors.

    Constraint:
        n must divide 180.

    Ring 1 gives the central flower.
    Ring m uses vectors separated by m steps.
    """
    if not valid_n(n):
        raise ValueError("n must be at least 3 and must divide 180.")

    step = 2 * math.pi / n
    directions = [vec(i * step, side_length) for i in range(n)]

    # Default: stop before the acute angle becomes too large
    if max_ring is None:
        max_ring = max(1, n // 4)

    rhombi = []

    for m in range(1, max_ring + 1):
        for i in range(n):
            base = (0.0, 0.0)
            for t in range(1, m):
                base = add(base, directions[(i + t) % n])

            a = directions[i]
            b = directions[(i + m) % n]

            verts = rhombus_vertices(base, a, b)
            angle = acute_angle_between(a, b)

            rhombi.append({
                "ring": m,
                "index": i,
                "angle": angle,
                "vertices": verts,
            })

    return rhombi


def draw_flower_puzzle(n=10, side_length=1.0, max_ring=None,
                       hide_ring=2, hide_index=0,
                       show_labels=True, figsize=(8, 8)):
    rhombi = generate_flower_rhombi(n, side_length=side_length, max_ring=max_ring)

    fig, ax = plt.subplots(figsize=figsize)
    patches = []

    for item in rhombi:
        poly = Polygon(item["vertices"], closed=True)
        patches.append(poly)

    collection = PatchCollection(
        patches,
        facecolor="#dfefff",
        edgecolor="black",
        linewidth=1.5,
        alpha=0.95
    )
    ax.add_collection(collection)

    # center point
    ax.plot(0, 0, "ko", ms=4)
    # This will label P
    #ax.text(0.03, 0.03, "P", fontsize=12, weight="bold")

    # labels
    #for item in rhombi:
        #c = polygon_centroid(item["vertices"])
        #if item["ring"] == hide_ring and item["index"] == hide_index:
        #    ax.text(c[0], c[1], "?", ha="center", va="center",
        #            fontsize=15, weight="bold", color="darkred")
        #elif show_labels:
        #    ax.text(c[0], c[1], f'{item["angle"]:.0f}°',
        #            ha="center", va="center", fontsize=9)

    all_x = [x for item in rhombi for (x, y) in item["vertices"]]
    all_y = [y for item in rhombi for (x, y) in item["vertices"]]
    pad = side_length * 1.2

    ax.set_xlim(min(all_x) - pad, max(all_x) + pad)
    ax.set_ylim(min(all_y) - pad, max(all_y) + pad)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Rhombus Flower Puzzle (n={n})", fontsize=14)

    return fig, ax, rhombi


if __name__ == "__main__":
    try:
        print(sys.argv[1])
        n = int(sys.argv[1])
    except:
        n = 10

    try:
        print(sys.argv[2])
        max_ring = int(sys.argv[2])
    except:
        max_ring = 4

    if 180 % n != 0:
        raise ValueError("n must divide 180")

    fig, ax, rhombi = draw_flower_puzzle(
        n=n,
        side_length=1.0,
        max_ring=max_ring,
        hide_ring=2,
        hide_index=0,
        show_labels=False #True
    )

    distinct_angles = sorted({round(r["angle"], 10) for r in rhombi})
    print(f"Valid n? {valid_n(n)}")
    print(f"n = {n}")
    print("Distinct acute rhombus angles in the picture:")
    for ang in distinct_angles:
        print(f"  {ang:.0f}°")

    plt.show()
