---
name: python-flit-core
version: 3.12.0
src: https://pypi.org/packages/source/f/flit_core/flit_core-{version}.tar.gz
depends: [python, python-build, python-requests, python-urllib3, python-chardet, python-idna, python-certifi, python-docutils]
---
# Get Package

# Build

python3 -m build  --wheel

# Install
PIP_CONFIG_FILE=/dev/null pip install --isolated  --root="$PKG_DIR" --ignore-installed --no-deps dist/*.whl
