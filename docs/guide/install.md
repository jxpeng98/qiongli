# Install Qiongli

Choose one CLI installation method, then run `qiongli install` to connect your Host. The current stable version is **2.7.0**.

## Direct download {#standalone-binary-download}

The standalone program includes research Skills, templates and Lite/Full MCP. No separate Python, Node.js or Rust installation is needed.

| Platform | Download |
|---|---|
| macOS Apple Silicon (ARM64, macOS 11+) | [tar.gz](https://github.com/jxpeng98/qiongli/releases/download/v2.7.0/qiongli-2.7.0-aarch64-apple-darwin.tar.gz) |
| Windows x64 | [zip](https://github.com/jxpeng98/qiongli/releases/download/v2.7.0/qiongli-2.7.0-x86_64-pc-windows-msvc.zip) |
| Linux x64 (glibc 2.35+) | [tar.gz](https://github.com/jxpeng98/qiongli/releases/download/v2.7.0/qiongli-2.7.0-x86_64-unknown-linux-gnu.tar.gz) |
| Linux ARM64 (glibc 2.35+) | [tar.gz](https://github.com/jxpeng98/qiongli/releases/download/v2.7.0/qiongli-2.7.0-aarch64-unknown-linux-gnu.tar.gz) |

Choose the platform archive under the release's **Assets**. **Source code** archives need a build. Binary packages do not cover Intel macOS, Windows ARM64, 32-bit systems or musl Linux. Windows includes the C runtime.

### Verify and run

Download [SHA256SUMS](https://github.com/jxpeng98/qiongli/releases/download/v2.7.0/SHA256SUMS) from the same release and compare the SHA-256 for your exact filename. Use `shasum -a 256 <filename>` on macOS, `sha256sum <filename>` on Linux, or `Get-FileHash <filename> -Algorithm SHA256` in PowerShell.

If the hashes match, extract into a new directory and run there:

```sh
./qiongli --version
./qiongli install
```

In PowerShell, use `.\qiongli.exe --version` and `.\qiongli.exe install`. To use the command from any directory, add the extracted directory to your user PATH and open a new terminal.

## Package managers {#package-managers}

npm and PyPI include the native executable and provide both `qiongli` and `ql`.

> **Cargo publication is pending.** Use the direct download, npm or PyPI for 2.7.0. Run the Cargo command only after [crates.io](https://crates.io/crates/qiongli) lists 2.7.0.

| Channel | Requirement | Install command |
|---|---|---|
| npm | Node.js 18+ | `npm install --global qiongli@2.7.0` |
| PyPI | Python 3.9+; use a virtual environment | `python -m pip install --upgrade "qiongli==2.7.0"` |
| Cargo (pending) | Rust 1.97+ and a native linker | `cargo install qiongli --version 2.7.0 --locked` |

These commands pin the same stable release. The pip pin also prevents an incompatible platform from silently selecting 1.x. npm prereleases use `qiongli@next`, which may differ from stable.

## Connect your Host {#first-use}

For a first installation, run these commands in order.

```sh
qiongli --version
qiongli install
qiongli mcp check
```

Choose Plugin and your Host, review the file plan and registration, and confirm each step. The Plugin includes Skills, the program and Full MCP.

For an upgrade, confirm that `qiongli --version` reports `2.7.0`, then run `qiongli install plugin` to refresh the [research Skills](using-agent-skills.md). Run `qiongli mcp check` after installation.

Open a new Host session. Ask it to list Qiongli tools and call `qiongli_config_status`. `mcp check` checks only the local protocol. Then try a research request from the [quickstart](../quickstart.md).

To see what still needs checking, run `qiongli doctor`, `qiongli install inventory`,
or `qiongli provider status`. Terminal summaries distinguish local installation,
provider configuration and untested session capabilities. Use `--text` when
capturing readable output; `--json` keeps the structured diagnostics.

Full MCP provides project saving, which still requires a preview and your approval;
Lite does not provide project saving. Provider status is offline. A configured
provider is not yet a verified connection: an optional
`qiongli provider test <provider> --confirm-network-request` makes one online
request. Platforms without credential storage cannot save API keys; public
settings remain configurable.

See [Plugin setup](../advanced/plugin-installation.md) for Host selection, language, hooks and DeepSeek profiles. Already installed? Follow the [upgrade guide](upgrade.md).
