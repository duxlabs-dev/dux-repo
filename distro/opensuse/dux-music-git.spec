%global debug_package %{nil}

Name:           dux-music-git
Version:        0.1.2+git547.50268476
Release:        1%{?dist}
Summary:        Music player for local files, music servers and YouTube Music (git)

# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-only AND OFL-1.1 AND Unlicense
URL:            https://github.com/duxlabs-dev/dux-music
Source0:        dux-music.tar.gz

BuildRequires:  make

Requires:       (libdux-qt-runtime0-git or libdux-qt-runtime0)
Recommends:     libdux-qt-runtime0-git
Requires:       libQt6Quick6
# Plays through mpv when installed, else with a built-in player for fewer formats
Recommends:     mpv
Recommends:     ffmpeg
# WebP covers and artist pictures
Recommends:     qt6-imageformats
Recommends:     xdg-utils
Suggests:       yt-dlp
Suggests:       pipewire-tools
Suggests:       wireplumber
Suggests:       gnome-keyring
Suggests:       google-noto-sans-cjk-fonts

Conflicts:      dux-music
Provides:       dmusic = %{version}-%{release}

%description
Dux Music plays local files and streams from Navidrome, Subsonic, Jellyfin
and YouTube Music in one library, with synced lyrics, offline copies, gapless
playback, an equalizer and scrobbling. A Go daemon does the playback, through
mpv when it is installed, and carries its own QML UI, run on dux-qt-runtime.

This is the git development package built from upstream master.

%prep
%setup -q -n dux-music

%build
# OBS has no network; distro Go may be older than go.mod requires.
# Use the Go toolchain bundled into the source tarball at OBS prep time.
case "$(uname -m)" in
    x86_64) GO_HOST_ARCH=amd64 ;;
    aarch64) GO_HOST_ARCH=arm64 ;;
    *) echo "unsupported architecture: $(uname -m)"; exit 1 ;;
esac
export PATH="$(pwd)/.go-toolchain/${GO_HOST_ARCH}/go/bin:${PATH}"
export GOTOOLCHAIN=local
export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw"

# Embeds the UI, builds the binary and collects the bundled licenses.
make build QTRUNTIME=0 \
    VERSION="%{version}" \
    COMMIT="$(echo %{version} | sed -n 's/.*\.\([a-f0-9]\{8\}\)$/\1/p')"

mkdir -p completions
core/bin/dmusic completion bash > completions/dmusic
core/bin/dmusic completion zsh > completions/_dmusic
core/bin/dmusic completion fish > completions/dmusic.fish

%install
make install QTRUNTIME=0 DESTDIR=%{buildroot} PREFIX=%{_prefix} \
    LICENSE_DIR=%{_licensedir}/%{name}

install -Dm644 completions/dmusic \
    %{buildroot}%{_datadir}/bash-completion/completions/dmusic
install -Dm644 completions/_dmusic \
    %{buildroot}%{_datadir}/zsh/site-functions/_dmusic
install -Dm644 completions/dmusic.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/dmusic.fish

%files
%dir %{_licensedir}/%{name}
%license %{_licensedir}/%{name}/LICENSE
%license %{_licensedir}/%{name}/THIRD_PARTY_LICENSES
%{_bindir}/dmusic
%{_datadir}/applications/dev.duxlabs.music.desktop
%{_datadir}/metainfo/dev.duxlabs.music.metainfo.xml
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/scalable
%dir %{_datadir}/icons/hicolor/scalable/apps
%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.music.svg
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/dmusic
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_dmusic
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/dmusic.fish

%changelog
* Wed Dec 30 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.2+git547.50268476-1
- Initial git package (commit 50268476)
