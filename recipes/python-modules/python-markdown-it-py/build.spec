---
name: python-markdown-it-py
version: 3.0.0
src: https://files.pythonhosted.org/packages/source/m/markdown-it-py/markdown-it-py-{version}.tar.gz
depends: [python-mdurl]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
