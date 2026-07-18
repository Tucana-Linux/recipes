---
name: yarn
version: 1.22.22
src: https://registry.npmjs.org/yarn/-/yarn-{version}.tgz
depends: [nodejs]
---
#ARCH_PKG=yarn
#ARCH_VAR=pkgver

# Get Package

# Build
# Install
npm install -g --prefix $PKG_DIR/usr /blfs/builds/$TAR
chmod -R u=rwX,go=rX $PKG_DIR
mkdir -p $PKG_DIR/usr/share/licenses/$PACKAGE
ln -s "../../../lib/node_modules/$PACKAGE/LICENSE" "$PKG_DIR/usr/share/licenses/$PACKAGE/"
