---
name: setuptools-rust
version: 1.12.1
src: https://files.pythonhosted.org/packages/source/s/setuptools_rust/setuptools_rust-{version}.tar.gz
depends: [python-semantic-version, rustc, python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
