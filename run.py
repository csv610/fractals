import os, sys, subprocess, time

BASE = os.path.dirname(os.path.abspath(__file__))

CATEGORIES = {
    "escape_time":       "Complex iteration (Mandelbrot, Julia, etc.)",
    "lsystems":           "L-system fractal curves",
    "ifs":                "Iterated Function Systems",
    "attractors":         "Strange attractors & chaotic maps",
    "cellular_automata":  "Cellular automata",
    "stochastic":         "Stochastic / random fractals",
    "physics":            "Physics-based models",
    "number_theory":      "Number theory & sequences",
    "tilings_geometric":  "Tilings & geometric patterns",
    "3d":                 "3D fractals",
    "classic":            "Classic function-based fractals",
}

def list_category(cat):
    d = os.path.join(BASE, "fractals", cat)
    if not os.path.isdir(d):
        return []
    return sorted(f[:-3] for f in os.listdir(d) if f.endswith(".py"))

def run_one(cat, name):
    print(f"\n{'='*60}")
    print(f"  {name}")
    print(f"{'='*60}")
    t0 = time.time()
    res = subprocess.run(
        [sys.executable, os.path.join(BASE, "fractals", cat, name + ".py")],
        capture_output=True, text=True, cwd=BASE)
    elapsed = time.time() - t0
    for line in res.stdout.strip().split("\n"):
        print(f"  {line}")
    if res.stderr:
        for line in res.stderr.strip().split("\n"):
            if "Warning" in line or "warn" in line.lower():
                print(f"  [!] {line}")
    print(f"  [{elapsed:.1f}s]")

def run_category(cat):
    print(f"\n{'#'*60}")
    print(f"  Category: {cat} — {CATEGORIES.get(cat, '')}")
    print(f"{'#'*60}")
    for name in list_category(cat):
        run_one(cat, name)

def run_all():
    for cat in CATEGORIES:
        run_category(cat)

def run_select(names):
    for name in names:
        for cat in list_category(cat):
            if name in list_category(cat):
                run_one(cat, name)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("Usage:")
        print("  python run.py                — list categories")
        print("  python run.py all            — run all fractals")
        print("  python run.py <category>     — run one category")
        print("  python run.py <fractal1> ... — run specific fractal(s)")
        print("\nCategories:")
        for cat, desc in CATEGORIES.items():
            names = list_category(cat)
            print(f"  {cat:20s} ({len(names):2d} fractals)  {desc}")
        print(f"\nTotal: {sum(len(list_category(c)) for c in CATEGORIES)} fractals")
    elif sys.argv[1] == "all":
        run_all()
    elif sys.argv[1] in CATEGORIES:
        run_category(sys.argv[1])
    else:
        for arg in sys.argv[1:]:
            for cat in CATEGORIES:
                if arg in list_category(cat):
                    run_one(cat, arg)
