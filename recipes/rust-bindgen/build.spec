---
name: rust-bindgen
version: 0.69.4
src: https://github.com/rust-lang/rust-bindgen/archive/v{version}/rust-bindgen-{version}.tar.gz
depends: [rustc, llvm]
make_depends: [rustc]
---
# Get Package

# Build

cargo build --release

# Installinstall -Dm755 target/release/cbindgen /usr/bin/
mkdir -p $PKG_DIR/usr/bin
install -Dm755 target/release/bindgen $PKG_DIR/usr/bin/
install -Dm755 target/release/bindgen /usr/bin/

# Method 2 install
cp -rpv $PKG_DIR /
