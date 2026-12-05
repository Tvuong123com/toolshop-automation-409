# toolshop-automation-409

![CI](https://github.com/Tvuong123com/toolshop-automation-409/actions/workflows/ci.yml/badge.svg)

Bộ kiểm thử tự động cho website Toolshop (`practicesoftwaretesting.com`) viết bằng Python, Pytest và Playwright theo mô hình Page Object Model.

## Phân công công việc

| Thành viên | GitHub | Phần phụ trách |
|---|---|---|
| Vương | `Tvuong123com` | Dựng repo, bảo vệ `main`, khung `conftest.py` & `pages/`, 4 test Smoke, review & merge PR #2, #4, #6 (PR #1) |
| Nhân | `NhanNguyen1612` | Test API, Route/Mock, data-driven JSON, test UI (bộ lọc, thanh trượt, giỏ hàng, tài khoản, tải tệp, tab mới), job BUGGY, `BUG_REPORT.md`, soát test AI & README (PR #2, #4, #6) |
| Đăng | `phudang0611-beep` | Kịch bản BDD (`pytest-bdd`), CI 3 trình duyệt kèm Docker `toolshop/`, ảnh CI & Trace Viewer (PR #3) |

## Cài đặt và chạy

### Cài môi trường

```powershell
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

URL đọc từ `.env` (`BASE_URL`, `API_URL`, `ROUTE_PREFIX`), không ghi cứng trong test.

### Chạy trên PROD

```bash
pytest -n 4                  # Chạy cả bộ 31 test trên máy cá nhân
pytest -m smoke -v           # Chạy 4 test smoke
pytest -m api -v             # Chạy 10 test API
pytest tests/bdd -v          # Chạy 2 test BDD
pytest --tracing retain-on-failure --screenshot only-on-failure --html=report.html --self-contained-html
```

### Chạy Regression trên BUGGY

```powershell
# Windows (PowerShell)
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
pytest -n 2 --tb=no
```

```bash
# macOS / Linux
BASE_URL=https://with-bugs.practicesoftwaretesting.com \
API_URL=https://api-with-bugs.practicesoftwaretesting.com \
ROUTE_PREFIX=/# \
pytest -n 2 --tb=no
```

| Môi trường | Cấu hình | Lý do |
|---|---|---|
| Máy cá nhân | `pytest -n 4` | Chạy nhanh hơn tuần tự; không dùng `-n auto` vì mở quá nhiều trình duyệt dễ bị site công khai timeout |
| CI (PROD) | `-n 2 --reruns 1` | Runner GitHub có 2 CPU; chạy lại 1 lần để tránh rớt do mạng chập chờn |
| CI (BUGGY) | `-n 2` (không rerun) | Lỗi thật trên BUGGY không mất khi chạy lại, bỏ rerun để không kéo dài thời gian chạy |

## Danh sách Test Case (31 tests)

### UI & Route/Mocking (19 tests)

| ID | Chức năng | Mô tả | Các bước | Input | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-UI-01 | Tìm kiếm (`smoke`) | Tìm theo từ khóa | Mở trang chủ, tìm `pliers` | `pliers` | Mọi tên sản phẩm hiện ra chứa `pliers` |
| TC-UI-02 | Sản phẩm (`smoke`) | Thêm 3 cái vào giỏ | Mở `Claw Hammer`, đặt SL `3`, bấm Add to cart | `Claw Hammer`, `3` | Toast báo thành công, badge giỏ hiện `3` |
| TC-UI-03 | Xác thực (`smoke`) | Đăng nhập sai | Mở `/auth/login`, nhập email không tồn tại | `nobody-here@example.com` | Hiện `Invalid email or password`, giữ nguyên trang login |
| TC-UI-04 | Liên hệ (`smoke`) | Gửi form trống | Mở `/contact`, bấm Send | *(trống)* | Hiện `Subject is required` và `Message is required` |
| TC-UI-05 | Tìm kiếm | Tìm từ khóa không có | Mở trang chủ, tìm `zzz-no-such-tool` | `zzz-no-such-tool` | Hiện `There are no products found.`, 0 sản phẩm |
| TC-UI-06 | Sắp xếp (`parametrize`) | Sắp xếp giá tăng dần | Mở trang chủ, chọn `price,asc` | `price,asc` | Giá trên trang đầu tăng dần |
| TC-UI-07 | Sắp xếp (`parametrize`) | Sắp xếp giá giảm dần | Mở trang chủ, chọn `price,desc` | `price,desc` | Giá trên trang đầu giảm dần |
| TC-UI-08 | Bộ lọc | Lọc danh mục Hammer | Tích checkbox `Hammer` | `Hammer` | Mọi tên sản phẩm hiện ra chứa `hammer` |
| TC-UI-09 | Thanh trượt giá | Hạ mức giá tối đa | Kéo thanh trượt giá phải về `20` | `20` | `aria-valuenow="20"`, mọi giá hiển thị <= 20 |
| TC-UI-10 | Sản phẩm | Xem chi tiết sản phẩm | Mở `Combination Pliers` | `Combination Pliers` | Tên khớp `Combination Pliers`, đơn giá > 0 |
| TC-UI-11 | Tab mới | Link GitHub mở tab mới | Bấm link GitHub ở chân trang | *(click)* | Tab mới mở đúng repo `practice-software-testing` |
| TC-UI-12 | Giỏ hàng | Kiểm tra tính tiền giỏ | Thêm 2 `Claw Hammer`, vào `/checkout` | `Claw Hammer`, `2` | Tiền dòng = `đơn giá x 2`, tổng giỏ khớp |
| TC-UI-13 | Giỏ hàng | Tiếp tục mua sắm | Thêm `Hammer`, vào giỏ, bấm `Continue Shopping` | `Hammer` | Quay lại trang chủ hiện danh sách sản phẩm |
| TC-UI-14 | Xác thực | Form đăng nhập trống | Mở `/auth/login`, bấm Login | *(trống)* | Hiện `Email is required` và `Password is required` |
| TC-UI-15 | Tài khoản | Dùng `storage_state` | Mở `/account` bằng `logged_in_page` | `test_user` | Hiện tiêu đề `My account` và tên `QA Bot` |
| TC-UI-16 | Tải tệp lên | Đính kèm tệp rỗng | Điền form Contact, đính kèm file 0 byte, gửi | `note.txt` (0 byte) | Hiện thông báo `Thanks for your message!` |
| TC-UI-17 | Tải tệp lên | Đính kèm tệp có chữ | Điền form Contact, đính kèm file có nội dung, gửi | `non_empty.txt` | Hiện lỗi `File should be empty.` |
| TC-UI-18 | Route | Chặn tải ảnh | Dùng `page.route` abort các request ảnh | Regex đuôi ảnh | Trang vẫn hiện danh sách tên sản phẩm |
| TC-UI-19 | Route | Mock danh sách rỗng | Dùng `page.route` trả về `EMPTY_PAGE` | `total: 0, data: []` | Hiện `There are no products found.`, 0 sản phẩm |

### REST API (10 tests)

| ID | Chức năng | Mô tả | Các bước | Input | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-API-01 | Products API | Cấu trúc JSON phân trang | Gọi `GET /products?page=1` | `page=1` | HTTP 200, đủ khóa phân trang, sản phẩm đủ `id`, `name`, `price > 0` |
| TC-API-02..05 | Search API (`parametrize` JSON) | Tìm từ file `search_keywords.json` | Gọi `GET /products/search?q=...` | `pliers`, `hammer`, `saw`, `wrench` | HTTP 200, mọi tên trả về chứa từ khóa |
| TC-API-06 | Auth API (`parametrize`) | Gọi API cần quyền | Gọi `GET /users/me` không token | *(không token)* | HTTP `401` |
| TC-API-07 | Products API (`parametrize`) | Sản phẩm không tồn tại | Gọi `GET /products/does-not-exist` | `does-not-exist` | HTTP `404` |
| TC-API-08 | Users API | Đăng ký body rỗng | Gọi `POST /users/register` với `{}` | `{}` | HTTP `422`, có lỗi trường `email` và `password` |
| TC-API-09 | Users API | Lấy thông tin cá nhân | Gọi `GET /users/me` kèm Bearer token | `auth_headers` | HTTP `200`, đúng `email` của `test_user` |
| TC-API-10 | Carts API | Tạo giỏ và đọc lại giỏ | `POST /carts` -> `POST /carts/{id}` -> `GET /carts/{id}` | `quantity=2` | Tạo `201`, giỏ lưu đúng 1 sản phẩm SL `2` |

### BDD (2 tests)

| ID | Chức năng | Mô tả | Các bước | Input | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-BDD-01..02 | Shopping Cart (`cart_flow.feature`) | Tìm kiếm, thêm giỏ, kiểm tra tiền | Tìm từ khóa, mở SP, thêm theo SL, vào giỏ | `Pliers` (SL 2), `Claw Hammer` (SL 3) | Đúng tên SP, tiền dòng = `đơn giá x SL`, đúng tổng giỏ |

## Kết quả chạy thực tế

### Smoke và Full suite trên PROD

![Chạy Smoke test](docs/screenshots/sprint3-smoke-terminal.png)

![Chạy toàn bộ 31 test trên PROD](docs/screenshots/sprint3-prod-terminal.png)

### GitHub Actions (3 trình duyệt) & Trace Viewer

![CI xanh](docs/screenshots/ci-green.png)

![Trace Viewer](docs/screenshots/trace-viewer.png)

### Regression trên BUGGY

Chạy nguyên bộ 31 test trên BUGGY ghi nhận **17 passed, 13 failed, 1 error**, bắt được **8 lỗi thật** (`BUG-001` đến `BUG-008`) và 2 trường hợp đỏ do khác môi trường (`/carts` trả `404`, token lưu ở `sessionStorage`). Xem chi tiết và ảnh từng lỗi trong [docs/BUG_REPORT.md](docs/BUG_REPORT.md).

![Terminal chạy BUGGY](docs/screenshots/sprint3-buggy-terminal.png)

![Báo cáo HTML BUGGY](docs/screenshots/buggy-regression.png)

## Sử dụng AI

Nhóm dùng AI viết nháp test kiểm tra tệp đính kèm không rỗng ở form liên hệ, commit nguyên bản trước rồi mới soát và sửa theo luật dự án:

| Test / Hạng mục | Công cụ | AI viết gì | Sai ở đâu | Nhóm sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_non_empty_attachment_shows_error` | Antigravity AI | Gọi thẳng `page.goto("/contact")`, `page.locator("#first_name")`, `time.sleep(1)`, `assert page.locator(".alert-danger").is_visible()`, thiếu docstring | Vi phạm POM (đặt locator CSS trong test), thiếu `ROUTE_PREFIX`, dùng `time.sleep(1)`, assertion lỏng không đọc nội dung lỗi | Dùng `ContactPage`, thêm `attachment_error` dùng `data-test`, bỏ `sleep`, siết `expect(contact.attachment_error).to_contain_text("File should be empty.")`, thêm docstring 3 ý | `5909afb` (AI draft), `54059aa` (sửa) |
| Job `test-buggy` (`ci.yml`), `BUG_REPORT.md`, `README.md` | Antigravity AI | Tạo khung job BUGGY, tổng hợp log lỗi và bảng test case | Job BUGGY ban đầu còn `--reruns 1`; bảng số liệu chưa đồng bộ sau khi thêm test thứ 31 | Chạy lại 31 test trên PROD & BUGGY, bỏ `--reruns 1` ở `ci.yml`, đồng bộ số liệu & ảnh chụp thực tế | `19b0328`, `c83c703` |
