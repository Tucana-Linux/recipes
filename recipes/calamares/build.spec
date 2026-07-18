---
name: calamares
version: 3.3.14
src: https://github.com/calamares/calamares/releases/download/v{version}/calamares-{version}.tar.gz
depends: [yamlcpp, kconfig, kcoreaddons, ki18n, kiconthemes, kpmcore, kio, qt6, git]
make_depends: [kf6, cmake, git, ecm]
patches:
  - calamares-$PKG_VER-tucana.patch
---
#HOLD_TUCANA

# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -DWITH_QT6=ON -Wno-dev -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install

# Install the configs
git clone https://github.com/rahulc07/calamares-configs.git
mkdir -p $PKG_DIR/usr/share/calamares/
cp -rpv calamares-configs/* $PKG_DIR/usr/share/calamares
