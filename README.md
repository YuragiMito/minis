MIC–ICM–NSPM Interdependent System (MINIS)

Closed abstract structural models:
- Mirror-Inversion Cycle (MIC)
- Inversion-Closure Model (ICM)
- Non-Selective Phase Model (NSPM)

Author: Yuragi Mito  
Affiliation: Rokkotsu Bar  
License: Creative Commons Attribution 4.0 International (CC BY 4.0)

---

## What this is

A set of minimal, self-contained structural models that render certain
foundational questions structurally inexpressible through closure mechanisms.

**No symbolic, semantic, physical, metaphysical, or interpretive meaning
is assumed or provided.**

The models concern structural behavior only.
They make no claims about the physical world, time, causality, ontology,
value, or applications.

---

## Core Structure

MINIS demonstrates a closed system through the interdependence of two layers:

### Selection Layer (MIC + ICM)
- **Differences exist**
- **Subject exists**
- **Forward motion** (MIC: one-way progression)
- **But does not expand infinitely**
- Closes through:
  - MIC: circular return (64 steps → origin)
  - ICM: inversion closure (depth=2 → origin)

### Non-Selection Layer (NSPM)
- **No differences**
- **Infinite possibility** (any coordinate possible)
- Acts as **opposing force** to selection
- Prevents unbounded expansion

### Interdependence
- Without NSPM: selection would expand infinitely
- Without MIC/ICM: nothing would be determined
- Together: they form a **closed system**

This structure can be summarized as:
- **循環して閉じる** (circular closure)
- **その裏には非選択層がある** (non-selection layer beneath)

---

## Note

This structure operates without intention.

---

## Core documents (PDFs)

All models are described in the `docs/` folder.

- **Mirror-Inversion Cycle (MIC)**  
  `docs/MIC.pdf`

- **Inversion-Closure Model (ICM)**  
  `docs/ICM.pdf`

- **Non-Selective Phase Model (NSPM)**  
  `docs/NSPM.pdf`

- **Structural Notes on Rejection and Misalignment**  
  `docs/Structural_Notes.pdf`

---

## Code

Reference implementations in Python are provided in the following directories:

- **`core/`** — Minimal model implementations
- **`demos/`** — Structural demonstrations
- **`examples/`** — Usage examples
- **`tests/`** — Invariant and consistency checks

---

## Quick start

### Core structure demonstration
```bash
python examples/core_structure_demo.py
```

Shows the essential structure of MINIS:
- Selection layer (MIC/ICM) closes through circularity
- Non-selection layer (NSPM) provides opposing force
- Together they form a closed system

### Closure visualization
```bash
python examples/closure_visualization.py
```

Demonstrates ICM closure behavior:
- depth=0: identity (no change)
- depth=1: inversion (half-cycle)
- depth=2: returns to origin (closure)
- depth≥2: periodic repetition (no new states)

### MIC circularity
```bash
python examples/mic_circularity.py
```

Shows that MIC forms a closed cycle:
- Forward progression step by step
- After 64 steps, returns to starting state
- Does not expand infinitely

### Interdependence demonstration
```bash
python examples/interdependence.py
```

Explains the interdependence of selection and non-selection layers:
- How MIC/ICM provide structure and motion
- How NSPM prevents unbounded expansion
- Why both are necessary for closure

### Einstein and Bohr perspectives
```bash
python examples/einstein_vs_bohr.py
```

This implementation includes both perspectives:
- Einstein's perspective: states have observer-independent reality
- Bohr's perspective: descriptions are context-dependent
- Both perspectives are present in the structure

### Model comparison
```bash
python examples/mic_icm_nspm_comparison.py
```

Compare MIC (time-like), ICM (space-like), and NSPM (boundary) on the same state.

### Time and Inversion
```bash
python examples/time_vs_inversion.py
```

Contrast deterministic evolution (MIC) with reversible inversion (ICM).

### Full demonstration with extensions
```bash
python examples/full_coupled.py
```

Complete demonstration including:
- Core structure verification
- Bohr-style observer (structural analogy)
- Einstein-style clock (structural analogy)
- Coupled execution

**No installation or package setup is required.**

---

## Extensions

See `docs/EXTENSIONS.md` for permitted ways to extend or experiment with these models.

**Any extension must preserve the core constraints:**

- No physical interpretation  
- No hierarchy among models  
- No overriding of model roles

---

## Maintenance and interaction policy

This repository is **passively maintained**.

- Updates may occur occasionally at the author's discretion.
- Issues, pull requests, comments, and questions are welcome,
  but responses are not guaranteed.
- The models are self-contained and do not require discussion,
  validation, or consensus to exist.
- Forking, adaptation, and external discussion are unrestricted.
- No endorsement or involvement is implied.

Thank you for your understanding.

---

## Note on the 64-state ORDER

The 64-state structure was inspired by examining the I Ching (易経) hexagram arrangement.
However, this model uses only the structural pattern, not the symbolic or interpretive meaning.
The I Ching itself retains its own meaning and value; MINIS simply borrows the numerical structure.

---

## Note on paper versions

The concrete ORDER example includes adjacent Hamming distances of 1, 2, 3, and 4.
Earlier paper versions (v1-v2) stated 1, 2, and 4 only.
A clarification update (v3) will correct this.

---

## License

This work is licensed under the **Creative Commons Attribution 4.0
International License (CC BY 4.0)**.

You are free to:
- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose,
  including commercial use

**Attribution is required:**
- You must give appropriate credit
- Provide a link to the license
- Indicate if changes were made
- This must not suggest endorsement by the original author

No additional restrictions apply.

Full license text:  
https://creativecommons.org/licenses/by/4.0/
