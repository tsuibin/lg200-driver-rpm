Name:           loonggpu-kernel
Version:        0.1
Release:        1.lns23
Summary:        LoongGPU (LG200) DKMS kernel module source for Loongnix Server
License:        MIT
URL:            https://github.com/phorcys/loonggpu-kernel-dkms
Source0:        loonggpu-kernel-dkms-lg200_oss_v2_packed.tar.gz
BuildArch:      noarch
BuildRequires:  dkms
Requires:       dkms

%description
DKMS source for the LoongGPU kernel-mode driver (single module loonggpu.ko).
The v2 driver uses the upstream gpuvm/vmbind/exec/syncobj/timeline model and
requires a 16 KiB page kernel plus DRM headers from Linux 6.8+ (drm_gpuvm.h,
drm_client_event.h, drm_dumb_buffers.h). See README.md for prerequisites and
the known build blocker on Loongnix Server 23.3 (kernel 6.6.52).

%prep
%setup -q -n loonggpu-kernel-dkms-lg200_oss_v2_packed

%build
# DKMS modules are built at install time by dkms, not at RPM build time.

%install
mkdir -p %{buildroot}%{_usrsrc}/%{name}-%{version}
cp -a . %{buildroot}%{_usrsrc}/%{name}-%{version}/
cat > %{buildroot}%{_usrsrc}/%{name}-%{version}/dkms.conf <<'DKMS'
PACKAGE_NAME="loonggpu-kernel"
PACKAGE_VERSION="%{version}"
BUILT_MODULE_NAME[0]="loonggpu"
DEST_MODULE_NAME[0]="loonggpu"
DEST_MODULE_LOCATION[0]="/updates/dkms"
AUTOINSTALL="yes"
MAKE[0]="make modules KERNEL_UNAME=${kernelver}"
DKMS

%post
dkms add -m %{name} -v %{version} --oknoconflict || :

%files
%{_usrsrc}/%{name}-%{version}

%changelog
* Sat Dec 12 2026 Local build <local@host>
- Initial DKMS packaging for LG200 driver audit
