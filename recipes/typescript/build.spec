---
name: typescript
version: 6.0.2
src: https://github.com/microsoft/TypeScript/archive/refs/tags/v{version}.tar.gz
depends: [nodejs]
make_depends: [nodejs, rsync, git]
---
# Get Package

# Build
npm ci
npm i -D hereby
npx hereby LKG

# Install
mkdir -p $PKG_DIR/usr/lib/node_modules/$PACKAGE
mkdir -p $PKG_DIR/usr/bin

rsync -r --exclude=.gitattributes bin lib package.json $PKG_DIR/usr/lib/node_modules/$PACKAGE
ln -sfv /usr/lib/node_modules/typescript/bin/{tsc,tsserver} $PKG_DIR/usr/bin
