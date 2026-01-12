# Theory

## Scope and Non-Claims

MINIS does **not** model physical reality, ontology, or value.
It does **not** assert correctness, priority, or optimality among MIC, ICM, and NSPM.

This system makes no claims about:
- the nature of the physical world
- measurement in real physics
- meaning, truth, or existence of states
- entropy as a physical quantity

MINIS only examines the structural consequences of applying
different **descriptive rules** to the same finite structure.

Nothing beyond this scope is implied.


## Descriptive Rules

MINIS consists of three distinct descriptive rules.
Each rule is defined by what it does **and what it does not do**.

### MIC — Minimal Invariant Cycle

MIC defines deterministic local state transition.

- operates on states
- advances state along a fixed finite order
- is reversible at the level of the order
- does not depend on observation or description
- does not interpret state meaning

MIC represents progression without loss or gain of information.


### ICM — Inversion Composition Model

ICM defines descriptive re-mapping without state evolution.

- operates on descriptions, not on time
- applies inversion by composition depth
- depth = 0 is identity
- repeated composition may erase distinctions
- does not evolve state
- does not perform selection

ICM represents re-description and coarse-graining.


### NSPM — Non-Selective Phase Model

NSPM declares unconditional structural equivalence.

- does not evolve state
- does not compose descriptions
- does not perform selection
- **does not detect distinctions or closure**
- declares all states structurally equivalent (boundary condition)

**NSPM is NOT an equality detector.**

Equivalence under NSPM is unconditional:
- `is_equivalent(a, b)` always returns `True`
- This is a boundary declaration, not a detection result
- Actual equality detection must use standard comparison (`==`)

NSPM represents the boundary condition where all distinctions
are rendered structurally inexpressible.

This is **not** a claim about physical or ontological equivalence.
It is a statement about the **limits of descriptive expressibility**
within the MINIS framework.


## Interdependence

The three rules are independent in operation
but interdependent in interpretation.

- MIC may evolve states indefinitely
- ICM may erase distinctions through composition
- NSPM declares the boundary where distinctions become inexpressible

No rule overrides another.
No hierarchy is implied.


## Notes on Closure and Equivalence

Closure is not a universal axiom of the system.
It is an order-dependent property that may or may not hold.

**Equivalence under NSPM** does not imply identity, truth, or unity.
It indicates that within the NSPM boundary condition,
all states are declared structurally equivalent.

**Detection of actual equality** (e.g., whether `state == icm.compose(state, 2)`)
is performed by standard comparison operators, not by NSPM.

MINIS treats NSPM equivalence as a **boundary declaration**,
not as an ontological statement or detection mechanism.