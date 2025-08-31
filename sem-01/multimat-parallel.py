import numpy as np
from concurrent.futures import ProcessPoolExecutor
import os

MAX = 500
NPROCS = os.cpu_count() or 2


def mult_block(args):
    # Función ejecutada en cada proceso
    a_block, b = args
    # np.dot está optimizado en C (puede usar BLAS)
    return a_block.dot(b)


def main():
    # A identidad y B como antes
    a = np.eye(MAX, dtype=np.int32)
    b = (100 + np.arange(MAX, dtype=np.int32))[:, None] * np.ones(
        (1, MAX), dtype=np.int32
    )

    # Particionar A en bloques de filas
    blocks = np.array_split(a, NPROCS, axis=0)

    with ProcessPoolExecutor(max_workers=NPROCS) as ex:
        parts = list(ex.map(mult_block, [(blk, b) for blk in blocks]))

    c = np.vstack(parts)

    # Impresión
    for i in range(MAX):
        for j in range(MAX):
            print(f"{c[i, j]}  ", end="")
        print()


if __name__ == "__main__":
    main()
