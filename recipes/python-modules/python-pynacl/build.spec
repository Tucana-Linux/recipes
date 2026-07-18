---
name: python-pynacl
version: 1.6.2
src: https://files.pythonhosted.org/packages/source/p/pynacl/pynacl-{version}.tar.gz
depends: [python, libsodium, python-cffi]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
