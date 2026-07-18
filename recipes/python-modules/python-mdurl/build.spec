---
name: python-mdurl
version: 0.1.2
src: https://files.pythonhosted.org/packages/source/m/mdurl/mdurl-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
