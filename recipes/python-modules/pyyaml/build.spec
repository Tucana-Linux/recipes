---
name: pyyaml
version: 6.0.3
src: https://files.pythonhosted.org/packages/source/p/pyyaml/pyyaml-{version}.tar.gz
depends: [python, libyaml]
---
# Get Package

# Build

python3 -m build --no-isolation --wheel --config-setting=--with-libyaml

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
