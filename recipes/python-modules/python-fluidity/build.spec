---
name: python-fluidity
version: 0.2.1
src: https://github.com/Tucana-Linux/fluidity/archive/refs/tags/{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
