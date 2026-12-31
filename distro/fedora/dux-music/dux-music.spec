%global debug_package %{nil}

Name:               dux-music
Version:            0.2.0
Release:            1%{?dist}
Summary:            Music player for local files, music servers and YouTube Music

# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
License:            MIT AND Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-only AND OFL-1.1 AND Unlicense
URL:                https://github.com/duxlabs-dev/dux-music
# Release tarball ships the submodules and vendored Go modules
Source0:            %{url}/releases/download/v%{version}/dux-music-%{version}.tar.gz

BuildRequires:      golang
BuildRequires:      make

Requires:           (dux-qt-runtime or dux-qt-runtime-git)
Recommends:         dux-qt-runtime
Requires:           qt6-qtdeclarative
Requires:           hicolor-icon-theme
# Plays through mpv when installed, else with a built-in player for fewer formats
Recommends:         mpv
Recommends:         (ffmpeg-free or ffmpeg)
# WebP covers and artist pictures
Recommends:         qt6-qtimageformats
Recommends:         xdg-utils
Suggests:           yt-dlp
Suggests:           pipewire-utils
Suggests:           wireplumber
Suggests:           gnome-keyring
Suggests:           google-noto-sans-cjk-vf-fonts

Conflicts:          dux-music-git
Provides:           dmusic = %{version}-%{release}

%description
Dux Music plays local files and streams from Navidrome, Subsonic, Jellyfin
and YouTube Music in one library, with synced lyrics, offline copies, gapless
playback, an equalizer and scrobbling. A Go daemon does the playback, through
mpv when it is installed, and carries its own QML UI, run on dux-qt-runtime.

%prep
%autosetup -p1

%build
export GOTOOLCHAIN=auto
export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw -buildvcs=false"

# Embeds the QML UI and collects the licenses of the bundled modules.
make build QTRUNTIME=0 VERSION=%{version}

mkdir -p completions
core/bin/dmusic completion bash > completions/dmusic
core/bin/dmusic completion zsh > completions/_dmusic
core/bin/dmusic completion fish > completions/dmusic.fish

%install
make install QTRUNTIME=0 DESTDIR=%{buildroot} PREFIX=%{_prefix} LICENSE_DIR=%{_licensedir}/%{name}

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
%doc README.md
%{_bindir}/dmusic
%{_datadir}/applications/dev.duxlabs.music.desktop
%{_datadir}/metainfo/dev.duxlabs.music.metainfo.xml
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
* Wed Dec 30 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.2.0-1
- Initial stable package
