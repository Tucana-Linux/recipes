---
name: python-pyqt5
version: 5.15.11
src: https://files.pythonhosted.org/packages/source/P/PyQt5/PyQt5-{version}.tar.gz
depends: [python, qt5, python-pyqt5-sip]
make_depends: [python-build, python-installer, python-pyqt-builder]
---
# Get Package

# Build
# Credit: Arch
sip-build \
    --confirm-license \
    --no-make \
    --api-dir /usr/share/qt/qsci/api/python \
    --pep484-pyi
cd build
make 

# Install
make INSTALL_ROOT=$PKG_DIR install

python -m compileall -d / $PKG_DIR/usr/lib
python -O -m compileall -d / $PKG_DIR/usr/lib
