#!/usr/bin/env bash
# build-rpms.sh — 用户态构建 LG200 驱动 RPM（Loongnix Server 23.3 / loongarch64）
#
# 无 root 环境下使用 ~/rpm-local 解包的 rpmbuild。
# 注意：loonggpu 内核模块需要 Linux 6.8+ DRM 头文件（drm_gpuvm.h 等）和
#       16 KiB 页内核。Loongnix Server 23.3 自带内核 6.6.52 缺这些头文件，
#       因此内核模块 RPM 在此环境只能作为 DKMS 源码包构建，实际编译需
#       在 6.8+ 内核树上进行（见 README.md 的 blocker 说明）。
set -Eeuo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
RPMBUILD="${RPMBUILD:-$HOME/rpm-local/root/usr/bin/rpmbuild}"
export LD_LIBRARY_PATH="${LD_LIBRARY_PATH:-}:$HOME/rpm-local/root/usr/lib64"
TOP="$HERE/rpmbuild"
mkdir -p "$TOP"/{BUILD,RPMS,SOURCES,SPECS,SRPMS}
cp -f "$HERE"/SOURCES/*.tar.gz "$TOP/SOURCES/" 2>/dev/null || true
cp -f "$HERE"/SPECS/*.spec "$TOP/SPECS/" 2>/dev/null || true
"$RPMBUILD" --define "_topdir $TOP" -ba "$TOP/SPECS/loonggpu-kernel.spec"
echo "RPMS:"
find "$TOP/RPMS" -name '*.rpm' -type f
