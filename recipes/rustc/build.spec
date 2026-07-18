---
name: rustc
version: 1.94.1
src: https://static.rust-lang.org/dist/rustc-{version}-src.tar.xz
depends: [curl, gcc, clang, libssh2]
make_depends: [llvm, curl, libssh2, cmake, gcc, clang]
---
# Get Package

# Build

cat << EOF > config.toml

# credit to LFS
# tell x.py to not keep printing an annoying warning
change-id = 136941
[llvm]
# When using system llvm prefer shared libraries
link-shared = true
download-ci-llvm = false

[build]
target = ["x86_64-unknown-linux-gnu", "i686-unknown-linux-gnu"]
docs = false

# install cargo as well as rust
extended = true

# Do not query new versions of dependencies online.
locked-deps = true

tools = ["cargo", "clippy", "rustdoc", "rustfmt"]

vendor = true

[install]
prefix = "/usr"
docdir = "share/doc/rustc"

[rust]
channel = "stable"
rpath = false
lto = "thin"
lld = false
codegen-units = 1

[target.x86_64-unknown-linux-gnu]
llvm-config = "/usr/bin/llvm-config"

[target.i686-unknown-linux-gnu]
cc = "/usr/bin/gcc"
cxx = "/usr/bin/g++"
ar = "/usr/bin/gcc-ar"
ranlib = "/usr/bin/gcc-ranlib"
llvm-config = "/usr/bin/llvm-config"

EOF

python3 ./x.py build --exclude src/tools/miri

# Install

export LIBSSH2_SYS_USE_PKG_CONFIG=1 &&
DESTDIR=${PWD}/install python3 ./x.py install &&
unset LIBSSH2_SYS_USE_PKG_CONFIG

chown -R root:root install
mkdir -p /pkgs/rustc/
cp -a install/* /pkgs/rustc

# Host install method 2 
cp -a install/* /
