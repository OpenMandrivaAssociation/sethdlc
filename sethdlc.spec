%define	debug_package	%nil

Summary:	Sethdlc utility for 2.4/2.6 kernels
Name:		sethdlc
Version:	1.18
Release:	14
License:	GPLv2+
Group:          System/Kernel and hardware
URL:		https://www.kernel.org/doc/Documentation/networking/generic-hdlc.txt
Source0:	http://www.kernel.org/pub/linux/utils/net/hdlc/%{name}-%{version}.tar.gz
Source1:	http://www.kernel.org/pub/linux/utils/net/hdlc/%{name}-%{version}.tar.gz.sign
Patch0:		sethdlc-no-kernel-headers.patch

BuildRequires:	make
%description
Sethdlc utility for 2.4/2.6 kernels. The sethdlc utility is used to configure
certain HDLC cards. General HDLC layer for Linux is an interface between
low-level hardware drivers for synchronous serial (HDLC) cards and the rest of
kernel networking.

%prep

%setup -q -n %{name}-%{version}
%autopatch -p1
# remove prebuilt binary included in the tarball
rm -f sethdlc

%build
%setup_compile_flags
%make CFLAGS="%{optflags}"

%install
install -d %{buildroot}%{_bindir}
install -m0755 sethdlc %{buildroot}%{_bindir}/

%files
%{_bindir}/sethdlc
