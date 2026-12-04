### zerocgo

Zero-`cgo` Go bindings for high-performance Rust libraries powered by [`scarf`](https://github.com/ekesti/scarf) and [`c0`](https://github.com/ekesti/c0).

Every package works with `CGO_ENABLED=0` across 64-bit `linux`, `darwin`, and `windows` (`amd64` and `arm64`), ships gzip-compressed embedded binaries on release tags, and supports app-level deduplication via `scarf bundle` + `-tags scarf_noembed`.

#### Graphics, UI & Desktop
- [`resvg`](https://github.com/zerocgo/resvg) — SVG rendering (`resvg`)
- [`lyon`](https://github.com/zerocgo/lyon) — 2D vector path tessellation (`lyon`)
- [`tiny-skia`](https://github.com/zerocgo/tiny-skia) — CPU 2D vector canvas (`tiny-skia`)
- [`taffy`](https://github.com/zerocgo/taffy) — CSS Flexbox & Grid layout (`taffy`)
- [`cosmic-text`](https://github.com/zerocgo/cosmic-text) — Rich text shaping, layout & glyph rasterization (`cosmic-text`)
- [`rfd`](https://github.com/zerocgo/rfd) — Native file & message dialogs (`rfd`)
- [`arboard`](https://github.com/zerocgo/arboard) — Cross-platform text, HTML, file & image clipboard (`arboard`)

#### Media & Documents
- [`image`](https://github.com/zerocgo/image) — Multi-format image codec & SIMD resize (`image` + `fast_image_resize`)
- [`rodio`](https://github.com/zerocgo/rodio) — Audio decoding & native OS playback (`rodio`)
- [`pdf`](https://github.com/zerocgo/pdf) — Pure-Rust PDF inspection & rendering (`hayro`)
- [`av1`](https://github.com/zerocgo/av1) — AVIF/AV1 image encoding (`ravif`)
- [`jxl`](https://github.com/zerocgo/jxl) — JPEG XL decoding with ICC color management (`jxl-oxide`)
- [`oxipng`](https://github.com/zerocgo/oxipng) — Lossless PNG optimization (`oxipng`)

#### Search, Scripting, Parsing & Physics
- [`tantivy`](https://github.com/zerocgo/tantivy) — Full-text BM25 search engine (`tantivy`)
- [`regex`](https://github.com/zerocgo/regex) — SIMD linear-time regex, lookaround regex & Aho-Corasick (`regex` + `fancy-regex` + `aho-corasick`)
- [`quickjs`](https://github.com/zerocgo/quickjs) — Embedded ES2023+ JavaScript runtime (`rquickjs` / QuickJS-NG)
- [`lol-html`](https://github.com/zerocgo/lol-html) — Streaming CSS-selector HTML rewriter (`lol_html`)
- [`rapier`](https://github.com/zerocgo/rapier) — 2D rigid-body physics engine (`rapier2d`)

### License

[MIT](LICENSE). Made by [Ray](https://github.com/so1ve) & [Ekesti Labs](https://github.com/ekesti) with ♥️
