---
name: cbindgen
version: 0.29.2
src: https://github.com/eqrion/cbindgen/archive/v{version}/cbindgen-{version}.tar.gz
depends: [libgcc]
make_depends: [rustc]
---
#TAG_OVERRIDE

# Get Package

# Build

cargo build --release

# Installinstall -Dm755 target/release/cbindgen /usr/bin/
mkdir -p $PKG_DIR/usr/bin
install -Dm755 target/release/cbindgen $PKG_DIR/usr/bin/
install -Dm755 target/release/cbindgen /usr/bin/

# Method 2 install
cp -rpv $PKG_DIR/* /
