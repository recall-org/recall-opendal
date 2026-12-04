# recall-opendal

This repository builds the Recall remote provider powered by Apache OpenDAL.
The package version in `Cargo.toml` is the release version source.
Keep the Apache-2.0 license and Rust 1.91 minimum.

Consume Recall through its CLI protocol. Do not read its SQLite database.
Keep CLI protocol 2 independent of remote transport version 1.
Send diagnostics to stderr. Keep machine output on stdout.
Keep credentials in the SDK, environment, or profile. Do not persist credentials.
Do not add code comments or documentation comments.

Before pushing, run these commands:

```sh
cargo audit --file Cargo.lock
cargo fmt --all -- --check
cargo clippy --all-targets --locked -- -D warnings
cargo test --locked
cargo run --locked -- --recall-extension-manifest > target/manifest.json
python3 scripts/verify-release.py manifest target/manifest.json
python3 scripts/verify-fs.py target/debug/recall-opendal
```

Use isolated storage for acceptance. Do not use a live Recall index.
Report real binary output and verification limits in each pull request.
Use signed-off Conventional Commits and open draft pull requests.

Releases use immutable `v<version>` tags and `.github/workflows/release.yml`.
Use only `-alpha.N`, `-beta.N`, or `-rc.N` for prereleases.
Never reuse a published version or move a release tag.
The release workflow publishes four archives and `checksums.txt` with the local `GITHUB_TOKEN`.
The registry in `recall-org/extensions` owns catalog updates through `catalog-sync.yml`.
Do not add cross-repository write secrets.
