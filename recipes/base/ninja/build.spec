---
name: ninja
version: 1.13.2
src: https://github.com/ninja-build/ninja/archive/v{version}/ninja-{version}.tar.gz
depends: [binutils, gcc, coreutils, python]
---
# Get Package

# Build

export NINJAJOBS=$(nproc)
python3 configure.py --bootstrap

# Install
mkdir -p /pkgs/ninja/usr/bin
install -vm755 ninja /pkgs/ninja/usr/bin/
install -vDm644 misc/bash-completion /pkgs/ninja/usr/share/bash-completion/completions/ninja
install -vDm644 misc/zsh-completion  /pkgs/ninja/usr/share/zsh/site-functions/_ninja

install -vm755 ninja /usr/bin/
install -vDm644 misc/bash-completion /usr/share/bash-completion/completions/ninja
install -vDm644 misc/zsh-completion  /usr/share/zsh/site-functions/_ninja
