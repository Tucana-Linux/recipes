---
name: python-fastnumbers
version: 5.1.1
src: https://files.pythonhosted.org/packages/source/f/fastnumbers/fastnumbers-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer, setuptools, setuptools-scm, wheel]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
