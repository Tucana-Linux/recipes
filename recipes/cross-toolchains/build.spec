---
name: cross-toolchains
version: UNKNOWN
src: https://github.com/xXTeraXx/cross-sh-tucana
---
# Get Package

git clone $URL

# Build aarch64
bash setup.sh
bash build_toolchain.sh
bash package.sh

# Cleanup and prepare for next

# Get Package

git clone $URL

# Build riscv64
bash setup.sh
sed -i 's/arm64/riscv64/g' toolchain.conf
sed -i 's/aarch64/riscv64/g' toolchain.conf
bash build_toolchain.sh
bash package.sh

# Cleanup and prepare for next

# Get Package

git clone $URL

# Build armhf (32)
bash setup.sh
sed -i 's/arm64/arm/g' toolchain.conf
sed -i 's/aarch64-linux-gnu/arm-linux-gnueabihf/g' toolchain.conf
bash build_toolchain.sh
bash package.sh
# Cleanup
