---
name: tomli-w
version: 1.2.0
src: https://files.pythonhosted.org/packages/source/t/tomli-w/tomli_w-{version}.tar.gz
depends: [python, libyaml]
---
# Get Package

# Build

python3 -m build -wn --skip-dependency-check

# Install
sudo python3 -m installer --destdir="$PKG_DIR" dist/*.whl
