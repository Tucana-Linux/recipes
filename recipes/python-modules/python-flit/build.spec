---
name: python-flit
version: 3.12.0
src: https://github.com/takluyver/flit/archive/{version}.tar.gz
depends: [python, python-build, python-requests, python-urllib3, python-chardet, python-idna, python-certifi, python-docutils]
---
# Get Package

# Build

python3 -m flit build --format wheel

# Install
PIP_CONFIG_FILE=/dev/null pip install --isolated  --root="$PKG_DIR" --ignore-installed --no-deps dist/*.whl
