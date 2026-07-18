---
name: python-natsort
version: 8.4.0
src: https://files.pythonhosted.org/packages/source/n/natsort/natsort-{version}.tar.gz
depends: [python-fastnumbers, python-typing-extensions, icu]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
