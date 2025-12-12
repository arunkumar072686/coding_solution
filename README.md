# Thoughtful.AI problem statement

This project contains a simple Python function that classifies packages based on their size and mass with   
unit tests using pytest.

## How It Works

A package is classified using these rules:

### Bulky
- Volume (width × height × length) ≥ 1,000,000 cm³  
**OR**
- Any dimension ≥ 150 cm

### Heavy
- Mass ≥ 20 kg

### Conditions
- **REJECTED**: if the package is both bulky and heavy  
- **SPECIAL**: if the package is bulky or heavy  
- **STANDARD**: if the package is neither bulky not heavy

---

## Files

- `package_classifer.py` — contains the `sort()` function  
- `test_package_classifer.py` — unit tests using pytest  
- `README.md` — project documentation

---

## How to Run

1. Clone the repository - git clone https://github.com/arunkumar072686/coding_solution.git

   cd coding_solution



2. Run the unit tests:

```bash
python3 -m pytest test_package_classifer.py -v

```
3. This should result in test execution like shown below

![alt text](image.png)

