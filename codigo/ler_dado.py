from scipy import spatial
import numpy as np
import tsplib95

def ler_tsp(path):    
    problem = tsplib95.load(path)
    n = problem.dimension

    nodes = sorted(problem.node_coords.keys())
    coords = [problem.node_coords[i] for i in nodes]

    d = spatial.distance.cdist(coords, coords, metric='euclidean')
    d = np.round(d).astype(int)

    return {
        "n": n,
        "d": d,
    }