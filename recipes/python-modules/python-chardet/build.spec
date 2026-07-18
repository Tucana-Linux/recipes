---
name: python-chardet
version: 5.2.0
src: https://github.com/chardet/chardet/archive/refs/tags/{version}.tar.gz
depends: [python]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
