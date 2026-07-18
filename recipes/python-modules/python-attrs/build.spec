---
name: python-attrs
version: 26.1.0
src: https://files.pythonhosted.org/packages/source/a/attrs/attrs-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
