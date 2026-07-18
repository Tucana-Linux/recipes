---
name: python-docutils
version: 0.22.4
src: https://files.pythonhosted.org/packages/source/d/docutils/docutils-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR/ dist/*.whl
