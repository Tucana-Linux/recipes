---
name: containerd
version: 2.1.1
src: https://github.com/containerd/containerd.git
depends: [runc]
make_depends: [go, git, btrfs-progs, libseccomp, go-md2man]
---
# Get Package

git clone $URL
git checkout tags/v$PKG_VER

# Build

sed -i 's,/usr/local,/usr,' containerd.service

make 
make man

# Install
make PREFIX=/usr DESTDIR=$PKG_DIR/ install

# credit to arch
install -Dm644 containerd.service $PKG_DIR/usr/lib/systemd/system/containerd.service
install -Dm644 man/*.8 -t $PKG_DIR/usr/share/man/man8
install -Dm644 man/*.5 -t $PKG_DIR/usr/share/man/man5
install -Dm644 contrib/autocomplete/ctr $PKG_DIR/usr/share/bash-completion/completions/ctr
install -Dm644 contrib/autocomplete/zsh_autocomplete $PKG_DIR/usr/share/zsh/site-functions/_ctr
