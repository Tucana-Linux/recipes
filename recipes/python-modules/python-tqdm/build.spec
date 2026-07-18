---
name: python-tqdm
version: 4.67.3
src: https://files.pythonhosted.org/packages/source/t/tqdm/tqdm-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR dist/*.whl
