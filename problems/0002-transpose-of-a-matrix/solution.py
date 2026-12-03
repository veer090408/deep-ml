def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    import numpy as np
    arr = np.array(a)
    a = []
    for i in arr.T :
        a.append(i.tolist())
    return a


    