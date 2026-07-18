---
name: python-cryptography
version: 46.0.7
src: https://files.pythonhosted.org/packages/source/c/cryptography/cryptography-{version}.tar.gz
depends: [python, glibc, libgcc, openssl, python-cffi]
make_depends: [python-build, python-installer, clang, git, llvm, setuptools, wheel, python-certifi, python-maturin]
---
# Get Package

# Build
python3 -m build --wheel --skip-dependency-check

# Install
sudo python3 -m installer --destdir=$PKG_DIR  dist/*.whl
