---
name: acorn
version: 8.16.0
src: https://registry.npmjs.org/acorn/-/acorn-{version}.tgz
depends: [nodejs]
---
#ARCH_PKG=acorn
#ARCH_VAR=pkgver

# Get Package

# Build
# inspired by https://gitlab.archlinux.org/archlinux/packaging/packages/acorn/-/blob/main/PKGBUILD?ref_type=heads
# Install
npm install -g --prefix $PKG_DIR/usr /blfs/builds/$TAR
chmod -R u=rwX,go=rX $PKG_DIR
mkdir -p $PKG_DIR/usr/share/licenses/$PACKAGE
ln -s "../../../lib/node_modules/$PACKAGE/LICENSE" "$PKG_DIR/usr/share/licenses/$PACKAGE/"
