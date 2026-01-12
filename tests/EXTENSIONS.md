# Extensions

This document lists **permitted extensions** of MINIS.
An extension is valid if it preserves the design constraints
defined in `THEORY.md`.

Extensions do not alter the core axioms.
They only add structure *around* them.


## Allowed Extensions

The following extensions are compatible with MINIS.


### 1. Alternative Orders

The state order (`ORDER`) may be replaced or generated.

Examples:
- different finite sizes
- non-binary symbols
- programmatically generated cycles
- reordered but finite structures

Constraint:
- MIC must remain deterministic and cyclic
- ICM must remain compositional over the same order


### 2. Alternative Inversion Rules (ICM)

The inversion operation may be modified.

Examples:
- different reflection offsets
- non-uniform inversion mappings
- depth-dependent inversion rules

Constraint:
- depth = 0 must remain identity
- composition must be deterministic
- ICM must not evolve state


### 3. Alternative Boundary Conditions (NSPM-like)

**Note: NSPM itself cannot be "extended" in the traditional sense,
as it is defined by unconditional equivalence declaration.**

However, NSPM-like boundary models may be constructed
that declare equivalence under specific structural conditions.

Examples:
- boundary models that declare equivalence only after specific operations
- multi-tier boundary conditions
- context-dependent boundary declarations

**Critical constraint:**
- Any NSPM-like model must be a **declaration**, not a **detector**
- It must not perform equality checks or closure detection
- It must not override MIC or ICM
- The original NSPM (unconditional `is_equivalent → True`) remains unchanged

**Important distinction:**
- **NSPM** (core): unconditional boundary declaration (`always True`)
- **NSPM-like** (extension): conditional boundary declarations with explicit conditions
- **Equality detection** (not NSPM): use Python `==` or equivalent


### 4. Additional Descriptive Layers

New descriptive layers may be added alongside MIC, ICM, NSPM.

Examples:
- probabilistic descriptors
- metric-based coarse-graining
- symbolic annotations

Constraint:
- new layers must not override MIC, ICM, or NSPM
- no hierarchy among descriptive rules may be introduced


### 5. Visualization and Interfaces

Visualization tools and interfaces are allowed.

Examples:
- grids, graphs, animations
- classical projections
- UI layers for exploration

Constraint:
- visualization must not redefine core behavior
- visualization must not assert interpretation


## Non-Allowed Extensions

The following changes are **outside the scope of MINIS**
and constitute separate models.


### A. Physical Interpretation

- mapping states to physical systems
- interpreting MIC as real time
- interpreting ICM as quantum inversion
- interpreting NSPM as metaphysical unity


### B. Ontological or Semantic Claims

- assigning meaning or truth to states
- asserting existence or non-existence
- defining "all states exist" as a fact


### C. Optimization or Preference

- selecting preferred rules
- ranking MIC / ICM / NSPM
- defining optimal depth or closure


### D. Implicit Hierarchies

- allowing one rule to dominate others
- collapsing rules into a single mechanism
- introducing decision logic among rules


### E. Redefining NSPM as a Detector

- **NSPM must not be redefined as an equality detector**
- NSPM is a boundary declaration (`is_equivalent → True`)
- Equality detection is performed by standard comparison (`==`)
- Extensions that turn NSPM into a detector violate core constraints


## Notes

Extensions may explore new behaviors,
but they must not retroactively redefine
what MINIS already specifies.

If an extension requires changing the axioms
listed in `THEORY.md`,
it is no longer an extension of MINIS,
but a new system.

**Special note on NSPM:**
NSPM is defined by unconditional equivalence declaration.
Any "extension" that adds conditions to `is_equivalent`
creates a **different model**, not an extension of NSPM.
Such models should be clearly labeled as "NSPM-like boundary models"
to avoid confusion.