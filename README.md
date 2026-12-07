# VariantPrioritizer
Clinical Variant Annotation &amp; Prioritization Pipeline

## Development Environment Setup (Windows + WSL2)

Because `cyvcf2` depends on Linux C libraries (`htslib`), this project runs on Windows inside **WSL2 (Ubuntu)** using a dedicated **Conda** environment (`vcf-env`) and **PyCharm**.

---

### 1. Install and Configure WSL2 & Ubuntu

1. Open **PowerShell** as Administrator and install WSL2 with Ubuntu:
   ```powershell
   wsl --install
   ```
2. Restart your computer if prompted, then launch **Ubuntu** from the Start menu and set up your Linux username and password.

---

### 2. Update Linux Packages and Install Essential CLI Utilities

In the **Ubuntu** terminal, update packages and install essential command-line utilities:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git wget build-essential
```

---

### 3. Install Miniconda and Create the Python Environment (`vcf-env`)

1. Download and install Miniconda inside Ubuntu:
   ```bash
   mkdir -p ~/miniconda3
   wget [https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh](https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh) -O ~/miniconda3/miniconda.sh
   bash ~/miniconda3/miniconda.sh -b -u -p ~/miniconda3
   rm ~/miniconda3/miniconda.sh
   ~/miniconda3/bin/conda init bash
   source ~/.bashrc
   ```
2. Create and activate the `vcf-env` environment with `cyvcf2`, `pandas`, `pytest`, `pip`, and `setuptools`:
   ```bash
   conda create -n vcf-env -c conda-forge -c bioconda cyvcf2 pandas pytest pip setuptools -y
   conda activate vcf-env
   ```

---

### 4. Configure Access to the Project Directory & Export `requirements.txt`

1. Navigate from Ubuntu to your Windows project directory:
   ```bash
   cd /mnt/c/Users/<windows-username>/PycharmProjects/VariantPrioritizer
   ```
2. Optionally export the installed packages to `requirements.txt`:
   ```bash
   pip list --format=freeze > requirements.txt
   ```

---

### 5. Configure the WSL2 Interpreter in PyCharm

1. Open the project in **PyCharm**.
2. Go to **File > Settings > Project: VariantPrioritizer > Python Interpreter**.
3. Click **Add Interpreter > On WSL** and select your **Ubuntu** distribution.
4. Choose **System interpreter** and point directly to the `python` binary inside `vcf-env`:
   ```text
   /home/<linux-username>/miniconda3/envs/vcf-env/bin/python
   ```
5. Click **OK** and then **Apply**.

---

### 6. Test Python Execution and `pytest`

Create or run `test_env.py` in the project root:

```python
import cyvcf2
import pandas as pd
import pytest


def test_imports_and_versions():
    assert cyvcf2 is not None
    assert hasattr(pd, "DataFrame")
    assert pytest.__version__ is not None


if __name__ == "__main__":
    df = pd.DataFrame({"variant": ["rs123", "rs456"], "qual": [99.0, 42.5]})
    print("pandas version:", pd.__version__)
    print("pytest version:", pytest.__version__)
    print("cyvcf2 module:", cyvcf2.__name__)
    print(df)
```

Run `pytest` from the active `(vcf-env)` terminal (or run `test_env.py` directly in PyCharm):

```bash
pytest
```

Choose System interpreter and point directly to the python executable inside vcf-env:

/home/<linux-username>/miniconda3/envs/vcf-env/bin/python


Click OK and then Apply.
