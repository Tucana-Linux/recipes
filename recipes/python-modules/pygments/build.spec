---
name: pygments
version: 2.20.0
src: https://files.pythonhosted.org/packages/source/P/Pygments/pygments-{version}.tar.gz
depends: [python]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl

cp -rpv $PACKAGE/* /
