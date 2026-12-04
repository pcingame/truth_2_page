# Sự Thật Thứ 2 — trang web

Trang giới thiệu, hỗ trợ, quyền riêng tư và điều khoản của game *Sự Thật Thứ 2* (The Second Truth). Web tĩnh (HTML + CSS), không có script và không tải tài nguyên bên ngoài.

- `index.html`, `support.html`, `privacy.html`, `terms.html`: tiếng Việt
- `en/…`: bản tiếng Anh
- `assets/`: CSS và ảnh minh họa

Dùng cho App Store Connect:

- Support URL: `…/support.html`
- Privacy Policy URL: `…/privacy.html`
- Marketing URL: `…/`

Xuất bản bằng Vercel (project `truth-2-page`), tự deploy mỗi khi push lên `main`.

## Sửa nội dung
Các trang HTML, `assets/style.css` và `assets/site.js` được sinh từ `tools/gen.py`. Sửa script rồi chạy `python3 tools/gen.py`, commit kết quả và push (Vercel tự deploy).
