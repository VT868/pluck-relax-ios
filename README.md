# Pluck & Relax (iOS)

Game mô phỏng nhổ lông giải toả căng thẳng cho iPhone và iPad.

- `Game/Resources/web/index.html` – toàn bộ game (HTML/JS, chạy offline).
- `Game/GameApp.swift` – vỏ native: WKWebView, rung Haptics, âm thanh.
- `ci/make_xcodeproj.py` – sinh `PluckRelax.xcodeproj` và `Game/Info.plist`. Chạy lại sau khi đổi phiên bản.
- `ci/build-number` – số build. Tăng lên 1 trước mỗi lần tải bản mới lên TestFlight, rồi chạy lại `make_xcodeproj.py`.
- `.github/workflows/ios.yml` – mỗi lần push: biên dịch kiểm tra. Chạy tay với "Upload to TestFlight" để ký và tải lên.
- `store/store-listing.md` – nội dung trang App Store.

## Secrets cần có trong repo
`ASC_KEY_P8` (khoá riêng của API App Store Connect). Key ID và Issuer ID có sẵn mặc định trong workflow, có thể ghi đè bằng secret `ASC_KEY_ID`, `ASC_ISSUER_ID`. Không commit khoá vào repo.
