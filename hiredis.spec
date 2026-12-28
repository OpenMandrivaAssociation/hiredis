%define soname 1.5.0
%define major 1
%define libname %mklibname hiredis
%define develname %mklibname hiredis -d

Summary:	A minimalistic C client library for Redis
Name:		hiredis
Version:	1.5.1
Release:	1
Group:		System/Libraries
License:	BSD
URL:		https://github.com/redis/hiredis/
Source0:	https://github.com/redis/hiredis/archive/v%{version}.tar.gz

BuildRequires:	make

%description 
Hiredis is a minimalistic C client library for the Redis database.

%package -n	%{libname}
Summary:        A minimalistic C client library for Redis
Group:          System/Libraries

%description -n	%{libname}
Hiredis is a minimalistic C client library for the Redis database.

%package -n	%{develname}
Summary:        Header files and libraries for hiredis C development
Group:          Development/C
Requires:	%{libname} = %{EVRD}
Provides:	hiredis-devel = %{EVRD}

%description -n	%{develname}
This package contains the header files and libraries to develop applications
using a Redis database.

%prep
%autosetup -p1

%build
%make_build OPTIMIZATION="%{optflags}" LDFLAGS="%{ldflags}" CC=%{__cc}

%install
make install PREFIX=%{buildroot}/%{_prefix} INSTALL_LIBRARY_PATH=%{buildroot}%{_libdir}
rm %{buildroot}%{_libdir}/*.a

%files -n %{libname}
%doc COPYING
%{_libdir}/libhiredis.so.%{soname}
%{_libdir}/libhiredis.so.%{major}

%files -n %{develname}
%doc README.md
%{_includedir}/%{name}
%{_libdir}/pkgconfig/%{name}.pc
%{_libdir}/*.so
