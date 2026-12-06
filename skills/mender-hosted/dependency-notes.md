# Conditional tools and operator bindings

Reading guidance requires no credentials or network. A real selected workflow
needs its supported mender-cli/artifact tools, mender-mcu/Zephyr/west/MCUboot
source/toolchain and actual board/network/storage configuration. curl/jq cover
API gaps where appropriate; Go/OpenSSL were historical CLI-build dependencies,
not an instruction to install them or a current qualification. LinkServer is
conditional on the project's authorised lab flashing path. No tools are vendored.

Verify current release/source/licence/pins and target compatibility before use.
Historical CLI2.0.0 limitations and API shapes are explicitly not a current
compatibility promise. Project-specific net/DSA fragments, zephyr-image/artifact
support, boot/signing configuration and flash addresses stay project-owned.

Server/region, tenant/PAT/account, approved targets/groups, client fork/pin and
cross-consumer smoke matrix, signing keys, secret materialisation and same-device
recovery snapshots are private operator inputs. They are required when relevant,
not optional simply because conditional software entries say required:false.
No secret resolver, deployment wrapper, credential, upload, acceptance, build,
firmware operation or provider service is implemented or invoked by this package.
