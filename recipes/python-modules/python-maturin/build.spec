---
name: python-maturin
version: 1.13.1
src: https://files.pythonhosted.org/packages/source/m/maturin/maturin-{version}.tar.gz
depends: [bzip2, glibc, xz, rustc, python]
make_depends: [python-build, python-installer]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
