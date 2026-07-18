---
name: python-roman-numerals-py
version: 4.1.0
src: https://files.pythonhosted.org/packages/source/r/roman_numerals_py/roman_numerals_py-{version}.tar.gz
depends: [python]
make_depends: [python-flit-core, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
