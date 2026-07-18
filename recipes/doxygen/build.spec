---
name: doxygen
version: 1.10.0
src: https://doxygen.nl/files/doxygen-{version}.src.tar.gz
---
#HOLD_TUCANA

# Get Package

# Build
mkdir build
cd build
grep -rl '^#!.*python$' | xargs sed -i '1s/python/&3/'

cmake -G "Unix Makefiles"         \
      -DCMAKE_BUILD_TYPE=Release  \
      -DCMAKE_INSTALL_PREFIX=/usr \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
