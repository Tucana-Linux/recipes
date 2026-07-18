---
name: glad
version: 2.0.8
src: https://github.com/Dav1dde/glad/archive/v{version}/glad-{version}.tar.gz
depends: [python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
