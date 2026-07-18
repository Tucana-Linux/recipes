---
name: cargo-c
version: 0.10.21
src: https://github.com/lu-zero/cargo-c/archive/v{version}/cargo-c-{version}.tar.gz
depends: [rustc]
make_depends: [rustc]
---
# Get Package

# Build
curl -LO https://github.com/lu-zero/cargo-c/releases/download/v$PKG_VER/Cargo.lock
export CFLAGS+=' -ffat-lto-objects'
cargo build --release

# Install
mkdir -p $PKG_DIR/usr/bin
cp target/release/{cargo-cbuild,cargo-cinstall,cargo-ctest} $PKG_DIR/usr/bin
