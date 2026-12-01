import argparse
import base64
import urllib.parse
from pathlib import Path

# 請替換為你實際部署的 GitHub Pages 網址
DEFAULT_BASE_URL = "https://yfhd-osu.github.io/file-drop/"


def generate_markdown_link(
    file_path: str,
    base_url: str = DEFAULT_BASE_URL,
    link_text: str | None = None,
    custom_filename: str | None = None,
) -> str:
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"找不到指定的檔案：{file_path}")

    raw_bytes = path.read_bytes()
    # 使用 URL-safe Base64 編碼並移除尾端填充等號以縮短網址
    b64_encoded = base64.urlsafe_b64encode(raw_bytes).decode("ascii").rstrip("=")

    target_name = custom_filename or path.name
    encoded_name = urllib.parse.quote(target_name, safe="")

    clean_base = base_url.rstrip("/") + "/"
    full_url = f"{clean_base}#name={encoded_name}&data={b64_encoded}"

    display_text = link_text or f"下載 {target_name}"
    return f"[{display_text}]({full_url})"


def main():
    parser = argparse.ArgumentParser(
        description="將本機檔案編碼為 GitHub Pages 靜態下載確認連結（適用於 Obsidian 與 PDF）"
    )
    parser.add_argument("file", help="要封裝的本機檔案路徑（例如 schema.sql）")
    parser.add_argument(
        "-u",
        "--url",
        default=DEFAULT_BASE_URL,
        help=f"GitHub Pages 網頁網址（預設：{DEFAULT_BASE_URL}）",
    )
    parser.add_argument("-t", "--text", default=None, help="Markdown 連結顯示文字")
    parser.add_argument("-n", "--name", default=None, help="覆寫下載時的預設檔名")

    args = parser.parse_args()
    md_link = generate_markdown_link(
        file_path=args.file,
        base_url=args.url,
        link_text=args.text,
        custom_filename=args.name,
    )
    print(md_link)


if __name__ == "__main__":
    main()
