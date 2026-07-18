---
name: markupsafe
version: 2.1.5
src: https://files.pythonhosted.org/packages/source/M/MarkupSafe/MarkupSafe-{version}.tar.gz
depends: [python]
---
# Get Package

# Build

python3 setup.py build

# Install
sudo python3 setup.py install --root="$PKG_DIR" --optimize=1
