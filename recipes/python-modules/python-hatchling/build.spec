---
name: python-hatchling
version: 1.27.0
src: https://files.pythonhosted.org/packages/source/h/hatchling/hatchling-{version}.tar.gz
depends: [python-packaging, python-pluggy, python, python-pathspec, python-editables]
make_depends: [python-trove-classifiers, python-build, python-installer]
---
#ARCH_PKG=python-hatchling
#ARCH_VAR=pkgver

# Get Package

# Build

python3 -m build -wn --skip-dependency-check

# Install
sudo python3 -m installer --destdir="$PKG_DIR" dist/*.whl
