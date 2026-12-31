%global debug_package %{nil}

Name:           dux-music
Version:        0.2.0
Release:        1%{?dist}
Summary:        Music player for local files, music servers and YouTube Music

# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-only AND OFL-1.1 AND Unlicense
URL:            https://github.com/duxlabs-dev/dux-music
Source0:        dux-music-%{version}.tar.gz
# Prebuilt usr/ trees: binary, desktop entry, metainfo, icon and licenses
Source1:        https://github.com/duxlabs-dev/dux-music/releases/download/v%{version}/dmusic-%{version}-x86_64.tar.gz
Source2:        https://github.com/duxlabs-dev/dux-music/releases/download/v%{version}/dmusic-%{version}-aarch64.tar.gz
ExclusiveArch:  x86_64 aarch64

Requires:       (libdux-qt-runtime0 or libdux-qt-runtime0-git)
Recommends:     libdux-qt-runtime0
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

Conflicts:      dux-music-git
Provides:       dmusic = %{version}-%{release}

%description
Dux Music plays local files and streams from Navidrome, Subsonic, Jellyfin
and YouTube Music in one library, with synced lyrics, offline copies, gapless
playback, an equalizer and scrobbling. A Go daemon does the playback, through
mpv when it is installed, and carries its own QML UI, run on dux-qt-runtime.

%prep
%setup -q -n dux-music-%{version}
%ifarch x86_64
tar -xzf %{SOURCE1}
%endif
%ifarch aarch64
tar -xzf %{SOURCE2}
%endif

%build
mkdir -p completions
usr/bin/dmusic completion bash > completions/dmusic
usr/bin/dmusic completion zsh > completions/_dmusic
usr/bin/dmusic completion fish > completions/dmusic.fish

%install
install -Dm755 usr/bin/dmusic %{buildroot}%{_bindir}/dmusic

install -Dm644 usr/share/icons/hicolor/scalable/apps/dev.duxlabs.music.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.music.svg

install -Dm644 usr/share/applications/dev.duxlabs.music.desktop \
    %{buildroot}%{_datadir}/applications/dev.duxlabs.music.desktop

install -Dm644 usr/share/metainfo/dev.duxlabs.music.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/dev.duxlabs.music.metainfo.xml

install -Dm644 completions/dmusic \
    %{buildroot}%{_datadir}/bash-completion/completions/dmusic
install -Dm644 completions/_dmusic \
    %{buildroot}%{_datadir}/zsh/site-functions/_dmusic
install -Dm644 completions/dmusic.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/dmusic.fish

%files
%license usr/share/licenses/dux-music/LICENSE
%license usr/share/licenses/dux-music/THIRD_PARTY_LICENSES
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
* Wed Dec 30 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.2.0-1
- Initial stable package
