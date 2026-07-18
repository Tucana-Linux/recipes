---
name: kapidox
version: 6.14
src: https://download.kde.org/stable/frameworks/{version}/kapidox-{version}.0.tar.xz
depends: [python]
make_depends: [pyproject-hooks, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
