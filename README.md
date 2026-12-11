# LG200 / loonggpu driver RPM packaging (Loongnix Server 23.3)

LG200 驱动的 loongarch64 / Loongnix Server 23.3 RPM 打包脚本与产物。

## 环境实测（只读 + 用户态构建）

- 系统：Loongnix Server 23.3 / loongarch64 / kernel 6.6.52-1.12.lns23
- 页大小：16 KiB（CONFIG_PAGE_SIZE_16KB=y，满足驱动要求）
- rpmbuild：用户态解包于 ~/rpm-local/root/usr/bin/rpmbuild（4.18.2），无 root、无需 dnf install

## 内容

- `SPECS/loonggpu-kernel.spec` — 内核驱动 DKMS 源码包 spec（noarch）
- `build-rpms.sh` — 用户态构建脚本（解包工具链 + rpmbuild -ba）
- `SOURCES/loonggpu-kernel-dkms-lg200_oss_v2_packed.tar.gz` — DKMS 源码包（956KB）
- `RPMS/` — 构建产物：loonggpu-kernel-0.1-1.lns23.noarch.rpm + src.rpm

## 构建结果（实测）

```
Wrote: .../SRPMS/loonggpu-kernel-0.1-1.lns23.src.rpm
Wrote: .../RPMS/noarch/loonggpu-kernel-0.1-1.lns23.noarch.rpm
```
无 rpm build 警告。命名遵循 loongnix 规则：`<name>-<version>-<release>.lns23.<arch>.rpm`。

## BLOCKER：本机内核 6.6.52 无法编译 loonggpu.ko

实测 `tools/build-native-module.py --compile-only` 失败，日志：
- `drm/drm_gpuvm.h: No such file or directory`
- `drm/drm_client_event.h: No such file or directory`
- `drm/drm_dumb_buffers.h: No such file or directory`

这三个头文件是 Linux 6.8+ 才引入的；驱动的 `gpu/loonggpu_drm_compat.h` 以
`LINUX_VERSION_CODE >= 7.2.0` 分流。上游 README 明确驱动目标内核为 7.1.7/7.2。
所以本仓库的 RPM 是 **DKMS 源码包**（安装后由 dkms 在具备 6.8+ 头文件的内核上编译），
不是预编译的 loonggpu.ko 二进制包。

## 未覆盖 / TODO

- libdrm-loonggpu 与 mesa-loonggpu 的 RPM：缺 meson/ninja（本机无、无法 dnf install），
  且 mesa 为 v2 模型（需 6.8+ DRM UAPI）。留待具备构建依赖的环境。
- 实际模块加载/硬件验证：需 LG200 硬件，本轮未做。
- 上游 issue/PR：未提交。
