import numpy as np

def matrixmul(a: list[list[int | float]],
              b: list[list[int | float]]) -> list[list[int | float]]:
    matriks_a = np.array(a)
    matriks_b = np.array(b)

    # Cek apakah jumlah kolom A sama dengan jumlah baris B
    if matriks_a.shape[1] != matriks_b.shape[0]:
        return -1

    mult = matriks_a @ matriks_b
    return mult.tolist()