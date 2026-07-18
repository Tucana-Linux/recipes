---
name: aardvark-dns
version: 1.17.1
src: https://github.com/containers/aardvark-dns/archive/refs/tags/v{version}.tar.gz
depends: [libgcc]
make_depends: [rustc]
---
# Get Package

# Build

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

cargo fetch --locked
cargo build --release --all-features --frozen

# Install
mkdir -p $PKG_DIR/usr/bin
install -vDm755 target/release/$PACKAGE  -t $PKG_DIR/usr/lib/podman

# Method 2 install
cp -rpv $PKG_DIR/* /
