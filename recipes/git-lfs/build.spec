---
name: git-lfs
version: 3.7.1
src: https://github.com/git-lfs/git-lfs/releases/download/v{version}/git-lfs-v{version}.tar.gz
depends: [git]
---
# Get Package

# Build
export CGO_CFLAGS="${CFLAGS}"
export CGO_CXXFLAGS="${CXXFLAGS}"

go mod vendor
go generate ./commands
go build .

# Install

install -Dm755 $PACKAGE $PKG_DIR/usr/bin/$PACKAGE

./$PACKAGE completion bash | install -Dm644 /dev/stdin \
  /pkgs/$PAKCAGE/usr/share/bash-completion/completions/$PACKAGE
./$PACKAGE completion fish | install -Dm644 /dev/stdin \
  $PKG_DIR/usr/share/fish/vendor_completions.d/$PACKAGE.fish
./$PACKAGE completion zsh | install -Dm644 /dev/stdin \
  $PKG_DIR/usr/share/zsh/site-functions/_$PACKAGE
