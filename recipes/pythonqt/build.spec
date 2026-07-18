---
name: pythonqt
version: 3.5.6
src: https://github.com/MeVisLab/pythonqt/archive/refs/tags/v{version}.tar.gz
depends: [python, qt5]
---
#HOLD_TUCANA

# Get Package

# Build

qmake-qt5 PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(sys.version.split(".")[:2]))')

make 

# Install
sudo make INSTALL_ROOT=$PKG_DIR/usr install

mkdir -p $PKG_DIR/usr/include/PythonQt/{gui,extensions/PythonQt_QtAll}
cp -p src/*.h $PKG_DIR/usr/include/PythonQt
cp -rp src/gui/*.h $PKG_DIR/usr/include/PythonQt/gui
cp extensions/PythonQt_QtAll/*.h $PKG_DIR/usr/include/PythonQt/extensions/PythonQt_QtAll/

mkdir -p $PKG_DIR/usr/lib
cp -a lib/*.so $PKG_DIR/usr/lib/
