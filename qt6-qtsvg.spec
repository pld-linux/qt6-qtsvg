# Note on packaging .cmake files for plugins:
# Base Qt6${component}Config.cmake file includes all existing Qt6${component}_*Plugin.cmake
# files, which trigger check for presence of plugin module in filesystem.
# Thus, for plugins separated into subpackages, we package plugins .cmake file
# together with module, and the rest of .cmake files in appropriate -devel subpackage.
#
# Conditional build:
# -- build targets
%bcond_without	doc				# Documentation
# -- build system
%bcond_with	samurai				# use ninja instead of samurai

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

Summary:	The Qt6 Svg library
Summary(pl.UTF-8):	Biblioteka Qt6 Svg
Name:		qt6-qtsvg
Version:	6.12.1
Release:	0.1
License:	LGPL v3 or GPL v2 or GPL v3 or commercial
Group:		X11/Libraries
Source0:	https://download.qt.io/official_releases/qt/6.12/%{version}/submodules/qtsvg-everywhere-src-%{version}.tar.xz
# Source0-md5:	555ef63561fcd5e72bf78ccf0cdf4d0f
URL:		https://www.qt.io/
BuildRequires:	EGL-devel
BuildRequires:	GConf2-devel
BuildRequires:	OpenGL-devel
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
BuildRequires:	hunspell-devel
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
BuildRequires:	libjpeg-devel
BuildRequires:	libmng-devel
BuildRequires:	libpng-devel >= 2:1.6.0
BuildRequires:	libstdc++-devel >= 6:10
BuildRequires:	liburing-devel
BuildRequires:	libva-devel
BuildRequires:	libwebp-devel
BuildRequires:	libxcb-devel >= 1.12
BuildRequires:	libxml2-devel
BuildRequires:	minizip-devel
BuildRequires:	mtdev-devel
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
BuildRequires:	protobuf-c-devel
BuildRequires:	protobuf-devel
BuildRequires:	pulseaudio-devel
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-devel-tools
BuildRequires:	python3-html5lib
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	re2-devel >=  20230601
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.047
%{?with_samurai:BuildRequires:	samurai}
BuildRequires:	sed >= 4.0
BuildRequires:	snappy-devel
BuildRequires:	speech-dispatcher-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	wayland-devel >= 1.15
BuildRequires:	xcb-util-cursor-devel >= 0.1.1
BuildRequires:	xcb-util-devel >= 0.1.1
BuildRequires:	xcb-util-image-devel >= 0.3.9
BuildRequires:	xcb-util-keysyms-devel >= 0.3.9
BuildRequires:	xcb-util-renderutil-devel >= 0.3.9
BuildRequires:	xcb-util-wm-devel >= 0.3.9
BuildRequires:	xorg-lib-libICE-devel
BuildRequires:	xorg-lib-libSM-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
BuildRequires:	xorg-lib-libXi-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel
BuildRequires:	xorg-lib-libXrender-devel >= 0.6
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.9.0
BuildRequires:	xorg-lib-libxkbcommon-x11-devel >= 0.9.0
BuildRequires:	xz
BuildRequires:	zlib-devel >= 1.0.8
BuildRequires:	zstd-devel >= 1.3
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt6 Svg library provides functionality for handling SVG images.

%description -l pl.UTF-8
Biblioteka Qt6 Svg udostępnia obsługę obrazów SVG.

%package -n Qt6Svg
Summary:	The Qt6 Svg library
Summary(pl.UTF-8):	Biblioteka Qt6 Svg
Group:		Libraries
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Widgets = %{version}

%description -n Qt6Svg
Qt6 Svg library provides functionality for handling SVG images.

%description -n Qt6Svg -l pl.UTF-8
Biblioteka Qt6 Svg udostępnia obsługę obrazów SVG.

%package -n Qt6Svg-devel
Summary:	Qt6 Svg library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 Svg - pliki programistyczne
Group:		X11/Development/Libraries
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Gui-devel = %{version}
Requires:	Qt6Svg = %{version}
Requires:	Qt6Widgets-devel = %{version}
Requires:	zlib-devel

%description -n Qt6Svg-devel
Qt6 Svg library - development files.

%description -n Qt6Svg-devel -l pl.UTF-8
Biblioteka Qt6 Svg - pliki programistyczne.

%package -n Qt6Svg-doc
Summary:	Qt6 Svg documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Svg w formacie HTML
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Svg-doc
Qt6 Svg documentation in HTML format.

%description -n Qt6Svg-doc -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Svg w formacie HTML.

%package -n Qt6Svg-doc-qch
Summary:	Qt6 Svg documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Svg w formacie QCH
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Svg-doc-qch
Qt6 Svg documentation in QCH format.

%description -n Qt6Svg-doc-qch -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Svg w formacie QCH.

%package -n Qt6Svg-examples
Summary:	Examples for Qt6 Svg library
Summary(pl.UTF-8):	Przykłady do biblioteki Qt6 Svg
Group:		X11/Development/Libraries
BuildArch:	noarch

%description -n Qt6Svg-examples
Examples for Qt6 Svg library.

%description -n Qt6Svg-examples -l pl.UTF-8
Przykłady do biblioteki Qt6 Svg.

%prep
%setup -q -n qtsvg-everywhere-src-%{version}

%build
# Make sure arg-less sub-invocations will follow our parallel build setting
export CMAKE_BUILD_PARALLEL_LEVEL="%__jobs"
%{?with_samurai:export SAMUFLAGS="%{_smp_mflags}"}
export VERBOSE=1
export CFLAGS="%{rpmcflags}"
export CXXFLAGS="%{rpmcxxflags}"
export LDFLAGS="%{rpmldflags}"

%cmake -B build \
	-GNinja \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	-DBUILD_qt3d=%{__ON_OFF qt3d} \
	-DBUILD_qtquick3d=%{__ON_OFF qtquick3d} \
	-DBUILD_qtquick3dphysics=%{__ON_OFF qtquick3dphysics} \
	-DBUILD_qtwebengine=OFF \
	%{?with_samurai:-DCMAKE_MAKE_PROGRAM:FILEPATH=/usr/bin/samu} \
	-DCMAKE_INSTALL_PREFIX=%{_prefix} \
	-DINSTALL_ARCHDATADIR=%{qt6dir} \
	-DINSTALL_BINDIR=%{qt6dir}/bin \
	-DINSTALL_LIBDIR=%{_libdir} \
	-DINSTALL_LIBEXECDIR=%{qt6dir}/libexec \
	-DINSTALL_DATADIR=%{_datadir}/qt6 \
	-DINSTALL_DOCDIR=%{_docdir}/qt6-doc \
	-DINSTALL_INCLUDEDIR=%{_includedir}/qt6 \
	-DINSTALL_EXAMPLESDIR=%{_examplesdir}/qt6 \
	-DINSTALL_MKSPECSDIR=%{qt6dir}/mkspecs \
	-DINSTALL_PLUGINSDIR=%{qt6dir}/plugins \
	-DINSTALL_QMLDIR=%{qt6dir}/qml \
	-DINSTALL_SYSCONFDIR=%{_sysconfdir}/qt6 \
	-DINSTALL_TRANSLATIONSDIR=%{_datadir}/qt6/translations \
	%{?with_samurai:-DNinja_EXECUTABLE:FILEPATH=/usr/bin/samu} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_NO_FEATURE_AUTO_RESET=ON \
	-DQT_GENERATE_SBOM:BOOL=OFF \
	-DQT_FEATURE_system_zlib=ON

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs
%endif

# kill unnecessary -L%{_libdir} from *.prl, *.pc
%{__sed} -i -e "s,-L%{_libdir} \?,,g" \
	$RPM_BUILD_ROOT%{_libdir}/*.prl \
	$RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc

mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-n Qt6Svg -p /sbin/ldconfig
%postun	-n Qt6Svg -p /sbin/ldconfig

%files -n Qt6Svg
%defattr(644,root,root,755)
%{_libdir}/libQt6Svg.so.*.*.*
%ghost %{_libdir}/libQt6Svg.so.6
%{_libdir}/libQt6SvgWidgets.so.*.*.*
%ghost %{_libdir}/libQt6SvgWidgets.so.6
%{qt6dir}/plugins/iconengines/libqsvgicon.so
%{qt6dir}/plugins/imageformats/libqsvg.so

%files -n Qt6Svg-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Svg.so
%{_libdir}/libQt6SvgWidgets.so
%{_libdir}/libQt6Svg.prl
%{_libdir}/libQt6SvgWidgets.prl
%{_includedir}/qt6/QtSvg
%{_includedir}/qt6/QtSvgWidgets
%{_pkgconfigdir}/Qt6Svg.pc
%{_pkgconfigdir}/Qt6SvgWidgets.pc
%{_libdir}/cmake/Qt6BuildInternals/StandaloneTests/QtSvgTestsConfig.cmake
%{_libdir}/cmake/Qt6Svg
%{_libdir}/cmake/Qt6SvgPrivate
%{_libdir}/cmake/Qt6SvgWidgets
%{_libdir}/cmake/Qt6Gui/Qt6QSvgIconPlugin*.cmake
%{_libdir}/cmake/Qt6Gui/Qt6QSvgPlugin*.cmake
%{qt6dir}/mkspecs/modules/qt_lib_svg.pri
%{qt6dir}/mkspecs/modules/qt_lib_svg_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_svgwidgets.pri
%{qt6dir}/modules/Svg.json
%{qt6dir}/modules/SvgWidgets.json
%{qt6dir}/metatypes/qt6svg_metatypes.json
%{qt6dir}/metatypes/qt6svgwidgets_metatypes.json

%if %{with doc}
%files -n Qt6Svg-doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtsvg

%files -n Qt6Svg-doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtsvg.qch
%endif

%files -n Qt6Svg-examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}
