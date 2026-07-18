---
name: python-looseversion
version: 1.3.0
src: https://files.pythonhosted.org/packages/source/l/looseversion/looseversion-{version}.tar.gz
depends: [python]
make_depends: [python-packaging, pyproject-hooks, python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
