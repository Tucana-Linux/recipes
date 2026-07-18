---
name: dbusmock
version: 0.38.1
src: https://github.com/martinpitt/python-dbusmock/releases/download/{version}/python_dbusmock-{version}.tar.gz
depends: [python]
make_depends: [python-packaging]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl

cp -rpv $PACKAGE/* /
