# toolshop-automation-409

![CI](https://github.com/Tvuong123com/toolshop-automation-409/actions/workflows/ci.yml/badge.svg)

Bộ kiểm thử tự động cho ứng dụng web Toolshop (`practicesoftwaretesting.com`) xây dựng bằng Python, Pytest và Playwright theo mô hình Page Object Model (POM), gồm 36 test cases (UI, Route/Mocking, REST API, BDD).

## Phân công công việc

| Thành viên | GitHub | Phần phụ trách |
|---|---|---|
| Vương | `Tvuong123com` | Khởi tạo repo, thiết lập bảo vệ nhánh `main`, khung `conftest.py` & `pages/`, test Smoke ban đầu, review & merge các PR |
| Nhân | `NhanNguyen1612` | Chuẩn hóa `pages/`, test UI (tìm kiếm, lọc, thanh trượt giá, giỏ hàng, tài khoản, tải tệp, tab mới), test API, Route/Mocking, BDD, job `buggy` trong CI, `docs/BUG_REPORT.md`, soát test AI & hoàn thiện `README.md` |
| Đăng | `phudang0611-beep` | Kịch bản BDD (`pytest-bdd`), cấu hình Docker `toolshop/` trong GitHub Actions 3 trình duyệt, ảnh CI & Trace Viewer |

## Cài đặt và chạy

### Cài đặt môi trường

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

URL gốc và URL API được đọc từ `.env` (`BASE_URL`, `API_URL`, `ROUTE_PREFIX`), không ghi cứng trong code test hoặc page object.

### Chạy trên PROD

```bash
pytest -n 4                  # Chạy cả bộ 36 test trên máy cá nhân
pytest -m smoke -v           # Chạy 6 test smoke
pytest -m api -v             # Chạy 13 test API
pytest tests/bdd -v          # Chạy 2 kịch bản BDD
pytest --tracing retain-on-failure --screenshot only-on-failure --html=report.html --self-contained-html
```

### Chạy Regression trên BUGGY

```powershell
# Windows (PowerShell)
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

```bash
# macOS / Linux
export BASE_URL=https://with-bugs.practicesoftwaretesting.com
export API_URL=https://api-with-bugs.practicesoftwaretesting.com
export ROUTE_PREFIX=/#
pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

### Cấu hình chạy song song

| Ở đâu | Cấu hình | Vì sao |
|---|---|---|
| Máy cá nhân | `pytest -n 4` | Nhanh hơn chạy tuần tự; không dùng `-n auto` vì mở quá nhiều trình duyệt vào site công khai dễ gặp `Page.goto: Timeout` |
| CI, job `test` | `-n 2 --reruns 1` | Runner GitHub có 2 CPU; chạy lại 1 lần để tránh rớt do mạng chập chờn, đỏ cả 2 lần mới tính lỗi |
| CI, job `buggy` | `-n 2` (không rerun) | Lỗi thật trên BUGGY không tự hết khi chạy lại; bỏ `--reruns` để phản ánh đúng và không kéo dài thời gian chạy |

## Bảng Test Case (36 test)

| ID | Chức năng | Mô tả (`file::test`) | Các bước | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-01 | Tìm kiếm UI | `tests/ui/test_search.py::test_search_keyword_shows_only_matching_products` | Mở trang chủ, nhập từ khóa và tìm | `"pliers"` | Caption chứa `pliers`, mọi tên sản phẩm chứa `pliers` |
| TC-02 | Tìm kiếm UI | `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message` | Mở trang chủ, tìm từ khóa không tồn tại | `"zzz-no-such-tool"` | Hiện `"There are no products found."`, 0 thẻ sản phẩm |
| TC-03 | Sắp xếp UI | `tests/ui/test_search.py::test_sort_by_price_orders_products[price,asc]` | Mở trang chủ, chọn sort giá tăng dần | `"price,asc"` | Danh sách giá trang 1 tăng dần |
| TC-04 | Sắp xếp UI | `tests/ui/test_search.py::test_sort_by_price_orders_products[price,desc]` | Mở trang chủ, chọn sort giá giảm dần | `"price,desc"` | Danh sách giá trang 1 giảm dần |
| TC-05 | Phân trang UI | `tests/ui/test_search.py::test_catalogue_next_page_shows_other_products` | Mở trang chủ, bấm trang kế tiếp | Trang 1 → Trang 2 | Danh sách sản phẩm trang 2 khác trang 1 |
| TC-06 | Bộ lọc UI | `tests/ui/test_filter.py::test_filter_category_hammer_shows_only_hammers` | Mở trang chủ, tích danh mục Hammer | `"Hammer"` | Mọi sản phẩm hiển thị có tên chứa `hammer` |
| TC-07 | Thanh trượt giá | `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20` | Giảm tay cầm giá tối đa bằng `PageDown` x4 | `presses=4` (max `20`) | `aria-valuenow="20"` và mọi giá sản phẩm `<= 20` |
| TC-08 | Chi tiết & Giỏ | `tests/ui/test_product.py::test_product_add_quantity_three_updates_cart_badge` | Mở sản phẩm, chọn số lượng 3, bấm Add to cart | `"Claw Hammer"`, `quantity=3` | Toast xác nhận thêm giỏ hàng, badge giỏ hiện `"3"` |
| TC-09 | Chi tiết sản phẩm | `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message` | Mở sản phẩm, bấm Add to cart | `"Combination Pliers"`, `quantity=1` | Toast đầu tiên có text `"Product added to shopping cart."` |
| TC-10 | Giỏ hàng UI | `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity` | Thêm 2 cái vào giỏ, mở trang giỏ hàng | `"Combination Pliers"`, `quantity=2` | Thành tiền dòng = `unit * 2`, tổng giỏ = tổng các dòng |
| TC-11 | Giỏ hàng UI | `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_product_list` | Thêm 1 sp vào giỏ, bấm Continue Shopping | `"Hammer"`, `quantity=1` | Quay về lưới sản phẩm trang chủ hiển thị bình thường |
| TC-12 | Đăng nhập UI | `tests/ui/test_auth.py::test_login_unknown_email_shows_invalid_credentials` | Mở `/auth/login`, đăng nhập tài khoản không tồn tại | `"nobody-here@example.com"` / `"Wrong-Password-123"` | Hiện `"Invalid email or password"`, giữ nguyên `/auth/login` |
| TC-13 | Đăng nhập UI | `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors` | Mở `/auth/login`, để trống và bấm Login | Email rỗng, mật khẩu rỗng | Hiện `"Email is required"` và `"Password is required"` |
| TC-14 | Liên hệ UI | `tests/ui/test_contact_account.py::test_contact_empty_form_shows_required_errors` | Mở `/contact`, để trống và bấm Send | Form rỗng | Hiện `"Subject is required"` và `"Message is required"` |
| TC-15 | Tải tệp lên | `tests/ui/test_contact_account.py::test_contact_attachment_with_content_is_rejected` | Điền form hợp lệ, đính kèm file `.txt` có nội dung, bấm Send | `note.txt` (`"not empty"`), subject `"webmaster"` | Chỉ hiện đúng lỗi `"File should be empty."` |
| TC-16 | Tài khoản (`storage_state`) | `tests/ui/test_contact_account.py::test_account_logged_in_user_sees_own_name` | Dùng `logged_in_page` mở `/account` | Tài khoản session `QA Bot` | Tiêu đề là `"My account"`, menu hiển thị `"QA Bot"` |
| TC-17 | Điều hướng | `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly` | Mở trang chủ, kiểm tra nhãn menu & nút tìm kiếm | Không có | Menu ghi `"Contact"`, nút tìm kiếm ghi `"Search"` |
| TC-18 | Tab mới | `tests/ui/test_navigation.py::test_footer_github_link_opens_in_new_tab` | Bấm link GitHub ở footer bằng `expect_page()` | Link footer GitHub | Tab mới mở repo GitHub Toolshop, tab cũ vẫn giữ danh sách |
| TC-19 | Chặn tài nguyên | `tests/ui/test_network.py::test_home_without_images_still_lists_products` | Dùng `page.route()` abort file ảnh rồi mở trang chủ | Pattern ảnh `png/jpg/webp/avif/svg` | Có request ảnh bị chặn và tên sản phẩm vẫn hiển thị |
| TC-20 | Giả lập mạng | `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` | Mock API `/products` trả danh sách rỗng | `EMPTY_PAGE` (`total=0`, `data=[]`) | Hiện `"There are no products found."` và 0 thẻ sản phẩm |
| TC-21 | Giả lập lỗi 500 | `tests/ui/test_network.py::test_home_when_product_api_fails_page_stays_usable` | Mock API `/products` trả HTTP 500 | Status `500` | Thanh điều hướng vẫn hiển thị usable và 0 thẻ sản phẩm |
| TC-22 | API Health | `tests/api/test_products_api.py::test_status_endpoint_returns_toolshop` | Gửi `GET /status` | Không có | Status `200`, JSON chứa `"Toolshop"` |
| TC-23 | API Danh mục | `tests/api/test_products_api.py::test_products_first_page_has_pagination_and_product_shape` | Gửi `GET /products?page=1` | `page=1` | Status `200`, đủ field phân trang và shape từng sản phẩm |
| TC-24 | API Tìm kiếm | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[pliers]` | Đọc JSON, gửi `GET /products/search?q=pliers` | `data/search_keywords.json` (`pliers`) | Status `200`, mọi tên trả về chứa `"pliers"` |
| TC-25 | API Tìm kiếm | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[hammer]` | Đọc JSON, gửi `GET /products/search?q=hammer` | `data/search_keywords.json` (`hammer`) | Status `200`, mọi tên trả về chứa `"hammer"` |
| TC-26 | API Tìm kiếm | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[saw]` | Đọc JSON, gửi `GET /products/search?q=saw` | `data/search_keywords.json` (`saw`) | Status `200`, mọi tên trả về chứa `"saw"` |
| TC-27 | API Tìm kiếm | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` | Đọc JSON, gửi `GET /products/search?q=wrench` | `data/search_keywords.json` (`wrench`) | Status `200`, mọi tên trả về chứa `"wrench"` |
| TC-28 | API Lỗi 4xx | `tests/api/test_products_api.py::test_protected_or_missing_resource_returns_4xx[/users/me-401]` | Gửi `GET /users/me` không kèm token | Không token | Trả mã `401` |
| TC-29 | API Lỗi 4xx | `tests/api/test_products_api.py::test_protected_or_missing_resource_returns_4xx[/products/does-not-exist-404]` | Gửi `GET /products/does-not-exist` | ID không tồn tại | Trả mã `404` |
| TC-30 | API Validation | `tests/api/test_users_api.py::test_register_empty_body_returns_422_with_field_errors` | Gửi `POST /users/register` với body `{}` | `{}` | Status `422` kèm lỗi của `email` và `password` |
| TC-31 | API Bảo mật | `tests/api/test_users_api.py::test_register_response_does_not_expose_password` | Gửi `POST /users/register` với user mới hợp lệ | User mới + strong password | Status `201`, JSON trả về không chứa key `password` |
| TC-32 | API Đăng nhập | `tests/api/test_users_api.py::test_login_with_own_account_returns_bearer_token` | Gửi `POST /users/login` bằng tài khoản `test_user` | `test_user` | Status `200`, có `access_token` và `token_type` là `bearer` |
| TC-33 | API Token | `tests/api/test_users_api.py::test_users_me_with_token_returns_own_profile` | Gửi `GET /users/me` kèm header Bearer token | `auth_headers` của `test_user` | Status `200`, `email` khớp với `test_user` |
| TC-34 | API Giỏ hàng | `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | Tạo giỏ `POST /carts`, thêm 2 sp, kiểm tra `GET /carts/{id}` | Sản phẩm đầu trang 1, `quantity=2` | Giỏ lưu đúng 1 dòng với `quantity=2` và đúng `product_id` |
| TC-35 | BDD Mua hàng | `tests/bdd/test_shopping_bdd.py::test_bdd_search_and_add_to_cart_calculates_line_total[pliers-Combination Pliers-2]` | Tìm từ khóa, mở sp, thêm 2 vào giỏ, kiểm tra giỏ | `pliers` / `Combination Pliers` / `2` | Badge hiện `2`, thành tiền dòng = đơn giá × 2 |
| TC-36 | BDD Mua hàng | `tests/bdd/test_shopping_bdd.py::test_bdd_search_and_add_to_cart_calculates_line_total[hammer-Claw Hammer-3]` | Tìm từ khóa, mở sp, thêm 3 vào giỏ, kiểm tra giỏ | `hammer` / `Claw Hammer` / `3` | Badge hiện `3`, thành tiền dòng = đơn giá × 3 |

## Kết quả chạy thực tế

### Kết quả trên PROD (`36 passed`)

Chạy đầy đủ 36 test trên PROD đạt **36 passed, 0 failed, 0 errors**:

![Báo cáo PROD 36 passed](docs/screenshots/prod-report.png)

### GitHub Actions (3 trình duyệt) & Trace Viewer

Workflow [.github/workflows/ci.yml](.github/workflows/ci.yml) chạy `test` song song trên 3 trình duyệt (`chromium`, `firefox`, `webkit` với `fail-fast: false`) kèm container Docker trong `toolshop/` và job `buggy` (`continue-on-error: true`):

![CI xanh 3 trình duyệt](docs/screenshots/ci-green.png)

![Trace Viewer](docs/screenshots/trace-viewer.png)

### Regression trên BUGGY

Chạy nguyên bộ 36 test trên `with-bugs.practicesoftwaretesting.com` ghi nhận **20 passed, 15 failed, 1 error** — bắt được **7 lỗi thật** (`BUG-001` đến `BUG-007`) và **6 test đỏ không tính** do khác môi trường / phiên bản `sprint5-with-bugs`. Chi tiết từng lỗi và ảnh chụp xem tại [docs/BUG_REPORT.md](docs/BUG_REPORT.md).

![Báo cáo HTML BUGGY](docs/screenshots/buggy-regression.png)

## Sử dụng AI

Nhóm sử dụng AI hỗ trợ viết nháp test kiểm tra tải tệp và chuẩn hóa bộ test theo hướng dẫn đồ án; mọi đoạn AI sinh ra đều commit nháp trước rồi soát, sửa theo quy tắc POM và assertion chặt:

| Test / Hạng mục | Công cụ | AI viết gì | Sai ở đâu | Nhóm sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_attachment_with_content_is_rejected` (trước đây là `test_contact_non_empty_attachment_shows_error`) | Antigravity AI | Gọi thẳng `page.goto("/contact")`, `page.locator("#first_name")`, `time.sleep(1)`, `assert page.locator(".alert-danger").is_visible()`, thiếu docstring | Vi phạm POM (đặt locator CSS trong test), thiếu `ROUTE_PREFIX`, dùng `time.sleep(1)`, assertion lỏng | Dùng `ContactPage`, bỏ `sleep`, siết `expect(contact.errors).to_have_text(["File should be empty."])`, bổ sung docstring 3 ý và chuyển vào `tests/ui/test_contact_account.py` | `5909afb` (AI draft), `54059aa` (sửa) |
| Chuẩn hóa toàn bộ 36 test, `ci.yml` và `docs/BUG_REPORT.md` | Antigravity AI | Tách và đổi tên test UI/API/BDD, bổ sung job `buggy`, đối chiếu output thật từ `report-buggy.html` | Ban đầu đặt nhầm thuộc tính `home.search_input` khi mock HTTP 500; bản cũ có `BUG-001` ảnh dòng chưa mở rộng chi tiết | Đổi kiểm tra sang `home.nav_home`/`nav_sign_in`, mở rộng chi tiết lỗi trong `report-buggy.html` để chụp `BUG-001.png` và đối chiếu lại 36/36 test trên PROD & BUGGY | Nhánh `feature/nhan-hoan-thien` |
