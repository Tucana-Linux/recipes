---
name: python-bcrypt
version: 5.0.0
src: https://files.pythonhosted.org/packages/source/b/bcrypt/bcrypt-{version}.tar.gz
depends: [python]
make_depends: [setuptools-rust, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
