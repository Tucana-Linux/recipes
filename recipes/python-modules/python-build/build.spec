---
name: python-build
version: 1.4.3
src: https://pypi.org/packages/source/b/build/build-{version}.tar.gz
depends: [python-flit-core, python-flit]
---
# Get Package

# Build

python3 -m build --wheel --skip-dependency-check --no-isolation

# Install
python3 -m installer --destdir=$PKG_DIR/ dist/*.whl
