---
name: python-genshi
version: 0.7.9
src: https://files.pythonhosted.org/packages/source/G/Genshi/Genshi-{version}.tar.gz
depends: [python, python-six]
make_depends: [wheel, python-build, python-six, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
