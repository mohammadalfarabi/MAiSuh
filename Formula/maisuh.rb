class Maisuh < Formula
  include Language::Python::Virtualenv

  desc "Salah ketik perintah di terminal? Misuh dulu, baru dikoreksi"
  homepage "https://github.com/mohammadalfarabi/MAiSuh"
  url "https://github.com/mohammadalfarabi/MAiSuh/archive/refs/tags/v0.1.0.tar.gz"
  sha256 "FILL_SHA256_AFTER_TAGGING"
  license "MIT"

  depends_on "python@3.12"

  def install
    virtualenv_install_with_resources
  end

  test do
    assert_match "command_not_found_handler", shell_output("#{bin}/maisuh init zsh")
  end
end
