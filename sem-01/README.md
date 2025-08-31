## 🧪 Lab 01 — Matrix Multiplication

### Objective

- Compare the performance of **sequential vs. parallel** programs in different languages.
- Understand why some languages (e.g., C) achieve better performance than others (e.g., Python with loops).
- Reflect on **Amdahl’s Law**: the impact of sequential sections in parallel programs.

### Implementations

1. **Python (multimat.py)**

   - Sequential triple-loop.
   - Shows Python’s interpreter overhead.
   - Optional: optimized parallel version with **NumPy/Numba**.

2. **C (multimat.c)**

   - Sequential version using nested loops.
   - Parallelized version (e.g., with OpenMP `#pragma omp parallel for`).
   - Demonstrates the performance gap between native compiled code and interpreted code.

3. **Java (Multimat.java)**
   - Sequential triple-loop.
   - Similar structure to Python and C for fair comparison.
   - Reflection on JVM warm-up and JIT compilation.

### Example Results

| Language | Mode       | Elapsed Time |
| -------- | ---------- | ------------ |
| Python   | Sequential | ~116 s       |
| C        | Sequential | ~0.24 s      |
| C        | Parallel   | ~0.07 s      |
| Java     | Sequential | ~0.3–0.5 s   |

_(Exact results depend on hardware and compiler settings.)_

### Key Learnings

- **C is faster** due to compilation to native code, no dynamic type checks, and loop optimizations.
- **Python is slower** when using explicit loops; using NumPy leverages C/Fortran backends and becomes competitive.
- **Parallel C** (OpenMP) achieves significant speedup (≈3–4× in tests) but still has sequential sections (initialization, printing, overhead).
- **Java** sits in the middle: slower at startup but the JIT can optimize hot loops.

---

## ⚙️ How to Run

### Python

```bash
cd lab01
time python3 multimat.py
```

### C

```bash
cd lab01
gcc multimat.c -o multimat -O3 -fopenmp
time ./multimat
```

### Java

```bash
cd lab01
time java multimat.java
```
