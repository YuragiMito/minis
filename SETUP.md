# MINIS v5 Setup Guide

## Quick Start (No Installation Required)

MINIS can be used directly without installation.

### 1. Download Repository

```bash
# Clone from GitHub
git clone https://github.com/yourusername/minis.git
cd minis

# Or download and extract ZIP
```

### 2. Verify Data

```bash
cd examples
python verify_mic_v5.py
```

Expected output:
```
✓ All MIC v5 data verified successfully!
```

### 3. Use in Your Code

```python
import sys
sys.path.insert(0, '../core')

from mic_model import MICv5

# Load 6-bit pattern
mic = MICv5.load_from_file('../data/mic_6bit_v5.txt')
mic.print_statistics()
```

---

## For Development

### Install Testing Tools

```bash
pip install -r requirements.txt
```

### Run Tests

```bash
pytest tests/
```

### Run Specific Test

```bash
pytest tests/test_mic_v5.py::TestGeneration -v
```

---

## File Structure

```
minis/
├── README.md              # Main documentation
├── LICENSE                # CC BY 4.0
├── requirements.txt       # pytest only
├── SETUP.md              # This file
│
├── data/                  # Complete ORDER data (2-9 bits)
│   ├── mic_2bit_v5.txt
│   ├── mic_3bit_v5.txt
│   ├── ...
│   └── mic_9bit_v5.txt
│
├── core/                  # Core implementations
│   └── mic_model.py      # MIC v5 implementation
│
├── examples/              # Usage examples
│   └── verify_mic_v5.py  # Data verification script
│
└── tests/                 # Unit tests
    └── test_mic_v5.py
```

---

## Usage Examples

### Load and Verify Pattern

```python
from core.mic_model import MICv5

# Load from file
mic = MICv5.load_from_file('data/mic_6bit_v5.txt')

# Verify
stats = mic.verify()
print(f"Complete: {stats['complete']}")
print(f"ΔH set: {stats['distance_set']}")
print(f"ΔH=1 ratio: {stats['dh1_ratio']:.1f}%")
```

### Generate New Pattern

```python
from core.mic_model import MICv5

# Generate 9-bit pattern
mic = MICv5(9, 'k3')
order = mic.generate()

print(f"Generated {len(order)} states")
mic.print_statistics()
```

### Save to File

```python
mic.save_to_file('my_pattern.txt')
```

---

## Troubleshooting

### ImportError: No module named 'core'

Add parent directory to path:

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
```

### Data files not found

Verify you're in the correct directory:

```bash
ls data/  # Should show mic_*bit_v5.txt files
```

Or specify full path:

```python
mic = MICv5.load_from_file('/full/path/to/data/mic_6bit_v5.txt')
```

---

## Next Steps

1. Read `docs/MIC_v5.pdf` for theory
2. Explore `examples/` for more usage patterns
3. Run tests with `pytest tests/`
4. Check `README.md` for citations and contact info

---

For questions or issues, see README.md for contact information.
