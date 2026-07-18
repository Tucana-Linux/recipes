---
name: runc
version: 1.4.1
src: https://github.com/opencontainers/runc/releases/download/v{version}/runc.tar.xz
depends: [libseccomp, criu]
make_depends: [git, go]
---
# Get Package

# Build

make runc 

# Install
install -Dm755 runc $PKG_DIR/usr/bin/runc
install -Dm644 contrib/completions/bash/runc \
    $PKG_DIR/usr/share/bash-completion/completions/runc
