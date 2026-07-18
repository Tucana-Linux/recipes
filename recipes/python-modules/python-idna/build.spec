---
name: python-idna
version: 3.11
src: https://github.com/kjd/idna/archive/refs/tags/v{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
