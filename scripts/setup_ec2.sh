#!/usr/bin/env bash
set -euo pipefail
sudo dnf update -y
sudo dnf install -y git docker mariadb105
sudo systemctl enable --now docker
sudo usermod -aG docker ec2-user
# Compose desde el repositorio oficial; verificar el checksum publicado.
version=v2.39.4
case "$(uname -m)" in
  x86_64) arch=x86_64 ;;
  aarch64) arch=aarch64 ;;
  *) echo 'Arquitectura no soportada'; exit 1 ;;
esac
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
asset="docker-compose-linux-${arch}"
curl -fsSL "https://github.com/docker/compose/releases/download/${version}/${asset}" -o "$tmpdir/$asset"
curl -fsSL "https://github.com/docker/compose/releases/download/${version}/${asset}.sha256" -o "$tmpdir/$asset.sha256"
(cd "$tmpdir" && sha256sum -c "$asset.sha256")
sudo mkdir -p /usr/local/lib/docker/cli-plugins
sudo install -m 755 "$tmpdir/$asset" /usr/local/lib/docker/cli-plugins/docker-compose
sudo docker compose version
sudo docker run --rm hello-world
echo 'Cierra la sesión SSH y vuelve a conectarte para aplicar el grupo docker.'
