### zerocgo

Zero-`cgo` Go bindings for high-performance Rust and C libraries powered by [`scarf`](https://github.com/ekesti/scarf) and [`c0`](https://github.com/ekesti/c0).

Every package works with `CGO_ENABLED=0` across 64-bit `linux`, `darwin`, and `windows` (`amd64` and `arm64`) and ships gzip-compressed embedded binaries on release tags. `scarf`-based packages also support app-level deduplication via `scarf bundle` + `-tags scarf_noembed`.

<!-- ZEROCGO_REPOS:START -->
#### 2D Graphics and Layout
- [`tiny-skia`](https://github.com/zerocgo/tiny-skia): CPU 2D vector canvas ([`tiny-skia`](https://github.com/linebender/tiny-skia))
- [`lyon`](https://github.com/zerocgo/lyon): 2D vector path tessellation ([`lyon`](https://github.com/nical/lyon))
- [`resvg`](https://github.com/zerocgo/resvg): SVG rendering ([`resvg`](https://github.com/linebender/resvg))
- [`taffy`](https://github.com/zerocgo/taffy): CSS Flexbox and Grid layout ([`taffy`](https://github.com/DioxusLabs/taffy))
- [`cosmic-text`](https://github.com/zerocgo/cosmic-text): Rich text shaping, layout, and glyph rasterization ([`cosmic-text`](https://github.com/pop-os/cosmic-text))

#### Media and Documents
- [`image`](https://github.com/zerocgo/image): Multi-format image codec and SIMD resize ([`image`](https://github.com/image-rs/image) + [`fast_image_resize`](https://github.com/Cykooz/fast_image_resize))
- [`av1`](https://github.com/zerocgo/av1): AVIF/AV1 image encoding ([`ravif`](https://github.com/kornelski/cavif-rs))
- [`jxl`](https://github.com/zerocgo/jxl): JPEG XL decoding with ICC color management ([`jxl-oxide`](https://github.com/tirr-c/jxl-oxide))
- [`oxipng`](https://github.com/zerocgo/oxipng): Lossless PNG optimization ([`oxipng`](https://github.com/oxipng/oxipng))
- [`rodio`](https://github.com/zerocgo/rodio): Audio decoding and native OS playback ([`rodio`](https://github.com/RustAudio/rodio))
- [`pdf`](https://github.com/zerocgo/pdf): Pure-Rust PDF inspection and rendering ([`hayro`](https://github.com/LaurenzV/hayro))

#### Desktop
- [`rfd`](https://github.com/zerocgo/rfd): Native file and message dialogs ([`rfd`](https://github.com/PolyMeilex/rfd))
- [`arboard`](https://github.com/zerocgo/arboard): Cross-platform text, HTML, file, and image clipboard ([`arboard`](https://github.com/1Password/arboard))

#### Text, Search, and HTML
- [`tantivy`](https://github.com/zerocgo/tantivy): Full-text BM25 search engine ([`tantivy`](https://github.com/quickwit-oss/tantivy))
- [`regex`](https://github.com/zerocgo/regex): SIMD linear-time regex, lookaround regex, and Aho-Corasick ([`regex`](https://github.com/rust-lang/regex) + [`fancy-regex`](https://github.com/fancy-regex/fancy-regex) + [`aho-corasick`](https://github.com/BurntSushi/aho-corasick))
- [`lol-html`](https://github.com/zerocgo/lol-html): Streaming CSS-selector HTML rewriter ([`lol-html`](https://github.com/cloudflare/lol-html))
- [`tree-sitter`](https://github.com/zerocgo/tree-sitter): Incremental parsing, AST queries, and syntax highlighting for 39 languages ([`tree-sitter`](https://github.com/tree-sitter/tree-sitter))

#### Scripting and Physics
- [`quickjs`](https://github.com/zerocgo/quickjs): Embedded ES2023+ JavaScript runtime ([`rquickjs`](https://github.com/DelSkayn/rquickjs) / [QuickJS-NG](https://github.com/quickjs-ng/quickjs))
- [`rapier`](https://github.com/zerocgo/rapier): 2D rigid-body physics engine ([`rapier2d`](https://github.com/dimforge/rapier))
<!-- ZEROCGO_REPOS:END -->
