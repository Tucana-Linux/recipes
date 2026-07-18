---
name: python-smartypants
version: 2.0.2
src: https://github.com/leohemsted/smartypants.py/archive/v{version}/smartypants-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
