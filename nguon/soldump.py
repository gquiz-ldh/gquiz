import sys, importlib
g = sys.argv[1]; m = importlib.import_module("ku" + g); U = getattr(m, "U" + g)
for ci in sorted(U):
    for ui, u in enumerate(U[ci]):
        print("## %d.%d %s" % (ci, ui, u["t"]))
        for di, d in enumerate(u["d"]):
            print("  # %s" % d["t"])
            for vi, (q, a) in enumerate(d["v"]):
                print("%d.%d.%d.%d Q: %s\n        A: %s" % (ci, ui, di, vi, q, a))
