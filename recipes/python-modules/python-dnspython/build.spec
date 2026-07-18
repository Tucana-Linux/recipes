---
name: python-dnspython
version: 2.8.0
src: https://files.pythonhosted.org/packages/source/d/dnspython/dnspython-{version}.tar.gz
depends: [python-idna, python, python-cryptography]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
