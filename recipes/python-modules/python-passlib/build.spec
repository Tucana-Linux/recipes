---
name: python-passlib
version: 1.7.4
src: https://files.pythonhosted.org/packages/source/p/passlib/passlib-{version}.tar.gz
depends: [python, python-bcrypt]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
