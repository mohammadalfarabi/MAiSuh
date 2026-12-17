TERMUX_PKG_HOMEPAGE=https://github.com/mohammadalfarabi/MAiSuh
TERMUX_PKG_DESCRIPTION="Salah ketik perintah di terminal? Misuh dulu, baru dikoreksi"
TERMUX_PKG_LICENSE=MIT
TERMUX_PKG_MAINTAINER=@mohammadalfarabi
TERMUX_PKG_VERSION=0.1.0
TERMUX_PKG_SRCURL=$TERMUX_PKG_HOMEPAGE/archive/refs/tags/v$TERMUX_PKG_VERSION.tar.gz
TERMUX_PKG_SHA256=FILL_SHA256_AFTER_TAGGING
TERMUX_PKG_DEPENDS="python"
TERMUX_PKG_PLATFORM_INDEPENDENT=true
TERMUX_PKG_BUILD_IN_SRC=true

termux_step_make_install() {
	pip install --no-deps --no-build-isolation --prefix="$TERMUX_PREFIX" .
}
