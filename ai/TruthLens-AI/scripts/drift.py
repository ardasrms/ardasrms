import numpy as np, sys
from scipy.spatial.distance import jensenshannon

baseline = np.load(sys.argv[1])["p"]
recent = np.atleast_1d(np.loadtxt(sys.argv[2]))
if not np.all((recent >= 0) & (recent <= 1)):
    raise ValueError("Expected probabilities")


def hist(x):
    return np.histogram(x, bins=10, range=(0, 1))[0] + 1


print("Jensen-Shannon distance", jensenshannon(hist(baseline), hist(recent), base=2))
