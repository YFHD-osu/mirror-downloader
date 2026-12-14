# 📦 mirror-downloader

**Serverless static file-drop links that preview and download Base64-encoded files directly in the browser — built for Obsidian notes and exported PDFs.**

[Quick Start](#-quick-start) · [Features](#-features) · [Tech Stack](#-tech-stack) · [Roadmap](#-roadmap)

---

## 💡 Concept

> Embed real downloadable files inside Markdown notes and exported PDFs without hosting a backend or managing expiring cloud storage links.

`mirror-downloader` pairs a zero-dependency Python CLI (`make_link.py`) with a single-file static confirmation page (`index.html`). The script encodes a local file into URL-safe Base64 and packs it into a URL hash fragment (`#name=...&data=...`). When someone clicks the link from Obsidian, Markdown, or a PDF, the browser decodes the payload locally, previews text files before saving, and triggers a clean download on confirmation.

> [!NOTE]
> Because file payloads are placed in the URL hash fragment (`#`), browsers do not transmit the encoded file contents to the hosting server in HTTP requests.

## ✨ Features

| Feature | Description |
| --- | --- |
| 🔗 **Serverless Link Packing** | `make_link.py` encodes any local file into unpadded URL-safe Base64 and outputs a ready-to-paste Markdown link. |
| 🛡️ **Client-Side Decoding** | `index.html` restores URL-safe Base64 to a binary `Blob` (`application/octet-stream`) 100% in-browser with zero backend dependencies. |
| 👀 **Automatic Text Preview** | Decodes and previews the first 4,000 UTF-8 characters for common text formats (`.sql`, `.txt`, `.md`, `.json`, `.csv`, `.py`, `.sh`, `.xml`, `.yaml`, `.yml`, `.html`, `.css`, `.js`). |
| 📊 **File Metadata & Validation** | Displays target filename, human-readable file size (`Bytes` / `KB` / `MB`), and clear error states for missing or corrupted parameters. |
| 🌗 **Tokyo Night Dark UI** | Clean, responsive single-card confirmation interface styled in Tokyo Night colors (Traditional Chinese UI). |
| 🔀 **Hash & Query Support** | Accepts both `#name=...&data=...` (recommended) and `?name=...&data=...` parameter formats. |

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/yfhd-osu/mirror-downloader.git
cd mirror-downloader

# 2. Deploy index.html to GitHub Pages (or preview locally)
python3 -m http.server 8000

# 3. Generate a Markdown download link for a local file
python3 make_link.py schema.sql -u https://yfhd-osu.github.io/mirror-downloader/
```

CLI options advanced usage/summary

```bash
python3 make_link.py <file> [-u URL] [-t TEXT] [-n NAME]
```

| Flag | Default | Description |
| --- | --- | --- |
| `file` | *(required)* | Path to the local file to encode (e.g., `schema.sql`). |
| `-u`, `--url` | `https://yfhd-osu.github.io/file-drop/` | Base URL where `index.html` is hosted. |
| `-t`, `--text` | `下載 <filename>` | Custom display text for the generated Markdown link. |
| `-n`, `--name` | Original filename | Override the default filename used when downloading. |

**Example with custom link text and download filename:**

```bash
python3 make_link.py ./dump.sql \
  -u https://yfhd-osu.github.io/mirror-downloader/ \
  -t "Download Lab Schema" \
  -n "lab_schema_v1.sql"
```

> [!TIP]
> You can also update `DEFAULT_BASE_URL` at the top of `make_link.py` so you don't need to pass `-u` on every run.

&lt;/details&gt;

> [!WARNING]
> Base64 encoding increases file size by ~33%, and browsers/PDF viewers impose URL length limits. Keep encoded files small (typically tens of kilobytes of scripts, configs, or SQL dumps).

## 🏗️ Tech Stack

| Layer | Technology | Purpose |
| --- | --- | --- |
| Frontend | HTML5, CSS3, Vanilla JS | Single-file download confirmation & client-side Base64 decoder (`index.html`) |
| CLI Tool | Python 3.10+ (stdlib only) | Local file encoder & Markdown link generator (`make_link.py`) |
| Hosting | GitHub Pages (or any static host) | Serves `index.html` with zero server maintenance |

&lt;details&gt;
&lt;summary&gt;Project file tree&lt;/summary&gt;

```text
mirror-downloader/
├── index.html       # Static confirmation page, Base64 decoder, UTF-8 preview & Blob downloader
├── make_link.py     # Zero-dependency Python CLI to generate Markdown download links
├── README.md        # Project documentation
├── llms.txt         # Concise LLM discovery card
└── llms-full.txt    # Detailed LLM technical reference
```

&lt;/details&gt;

## 🗺️ Roadmap

- [x] Client-side URL-safe Base64 decoding and `Blob` download confirmation UI
- [x] Automatic UTF-8 preview (first 4,000 characters) for common text/code extensions
- [x] Zero-dependency Python CLI with custom URL, link text, and filename flags
- [ ] Optional gzip/deflate compression in URL payloads to fit larger files
- [ ] English / Traditional Chinese UI language toggle on `index.html`
- [ ] Copy-to-clipboard button in the text preview panel

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-feature`.
3. Commit your changes: `git commit -m "Add your feature"`.
4. Push to your branch and open a Pull Request.

## 📄 License

Licensed under the [MIT License](https://www.google.com/search?q=LICENSE).

Built by [YFHD](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fyfhd-osu).
