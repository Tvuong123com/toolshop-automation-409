# BUG_REPORT - Toolshop BUGGY

Mỗi lỗi được tính khi xanh trên PROD, đỏ trên BUGGY, sai so với nghiệp vụ và có ảnh/trace kèm theo. Các test đỏ do cùng một nguyên nhân chỉ tính 1 lỗi.

- **Lệnh chạy:**
  ```powershell
  $env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
  $env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
  $env:ROUTE_PREFIX="/#"
  pytest -n 2 --tb=no
  ```
- **Ngày chạy:** 2026-12-05 (commit `2cf898a`, bộ 31 test)
- **Kết quả:** PROD `31 passed` | BUGGY `17 passed, 13 failed, 1 error` (8 lỗi thật, 2 khác môi trường)

![Terminal chạy BUGGY](screenshots/sprint3-buggy-terminal.png)

![Báo cáo HTML BUGGY](screenshots/buggy-regression.png)

## Bảng tổng hợp lỗi

| Mã | Chức năng | Tiêu đề | Mức độ | Test phát hiện |
|---|---|---|---|---|
| BUG-001 | Search API | `GET /products/search?q=wrench` trả cả sản phẩm không chứa `wrench` | High | `test_search_api_returns_only_matching_names[wrench]` |
| BUG-002 | Giỏ hàng | Thành tiền dòng (`line-price`) luôn hiện `$00.00` | Critical | `test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-003 | Sản phẩm / Giỏ hàng | Thêm vào giỏ hiện toast lỗi `"Oeps, something went wrong."` | High | `test_cart_add_claw_hammer_quantity_three_updates_badge` |
| BUG-004 | Đăng nhập | Gửi form trống không hiện lỗi bắt buộc từng ô | Medium | `test_login_empty_form_shows_required_errors` |
| BUG-005 | Tìm kiếm | Không có sản phẩm nhưng không hiện `"There are no products found."` | Medium | `test_search_unknown_keyword_shows_no_results_message` |
| BUG-006 | Liên hệ | Chọn Subject rồi vẫn báo `"Subject is required"` khi bấm Send | High | `test_contact_empty_attachment_submits_successfully` |
| BUG-007 | Giỏ hàng | Thiếu nút `"Continue Shopping"` trong trang giỏ hàng | Medium | `test_cart_continue_shopping_returns_to_home` |
| BUG-008 | Lọc giá | Hạ thanh trượt giá tối đa xuống 20 không gọi API lọc sản phẩm | High | `test_filter_price_slider_caps_displayed_prices` |

## Chi tiết các lỗi

### BUG-001 - Search API `q=wrench` trả về sản phẩm không liên quan

- **Chức năng:** Search API (`GET /products/search`)
- **Môi trường:** `https://api-with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Gửi `GET /products/search?q=wrench`.
  2. Kiểm tra trường `name` của các phần tử trong `data`.
- **Mong đợi:** Mọi tên sản phẩm trả về đều chứa `wrench`.
- **Thực tế:** Trả về `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` (dư 3 sản phẩm khác).
- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Evidence:** `docs/screenshots/BUG-001.png`, artifact `report-buggy`

![BUG-001](screenshots/BUG-001.png)

### BUG-002 - Giá dòng (`line-price`) trong giỏ hàng luôn hiện `$00.00`

- **Chức năng:** Giỏ hàng (`/#/checkout`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Mở sản phẩm `"Claw Hammer"` (giá `$11.48`), chọn SL `2`, bấm Add to cart.
  2. Mở trang giỏ hàng `/#/checkout`.
- **Mong đợi:** Cột thành tiền dòng hiện `$22.96` (`$11.48 x 2`).
- **Thực tế:** Cột `line-price` hiện `$00.00` (`assert [0.0] == [22.96]`).
- **Detected by:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`
- **Evidence:** `docs/screenshots/BUG-002.png`, trace trong artifact `report-buggy`
- **Notes:** 2 test BDD trong `tests/bdd/test_cart_flow.py` (`[Pliers-Pliers-2]` và `[Hammer-Claw Hammer-3]`) cùng đỏ vì lỗi này, tính chung 1 lỗi.

![BUG-002](screenshots/BUG-002.png)

### BUG-003 - Thêm vào giỏ hiện toast lỗi `"Oeps, something went wrong."`

- **Chức năng:** Chi tiết sản phẩm / Giỏ hàng
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Mở `"Claw Hammer"`, nhập số lượng `3`.
  2. Bấm Add to cart.
- **Mong đợi:** Hiện toast thành công `"Product added to shopping cart."`.
- **Thực tế:** Badge giỏ lên `3` nhưng toast hiện nền đỏ với dòng `"Oeps, something went wrong."`.
- **Detected by:** `tests/ui/test_smoke.py::test_cart_add_claw_hammer_quantity_three_updates_badge`
- **Evidence:** `docs/screenshots/BUG-003.png`, trace trong artifact `report-buggy`

![BUG-003](screenshots/BUG-003.png)

### BUG-004 - Gửi form đăng nhập trống không báo lỗi từng ô

- **Chức năng:** Đăng nhập (`/#/auth/login`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Mở `/#/auth/login`, không nhập email và mật khẩu.
  2. Bấm Login.
- **Mong đợi:** Hiện `"Email is required"` (`email-error`) và `"Password is required"` (`password-error`).
- **Thực tế:** Không hiện 2 lỗi này; form gửi thẳng lên server và chỉ hiện `"Invalid email or password"`.
- **Detected by:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`
- **Evidence:** `docs/screenshots/BUG-004.png`, trace trong artifact `report-buggy`

![BUG-004](screenshots/BUG-004.png)

### BUG-005 - Không hiện thông báo `"There are no products found."` khi kết quả rỗng

- **Chức năng:** Tìm kiếm & danh sách sản phẩm
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Mở trang chủ BUGGY.
  2. Tìm từ khóa không có `"zzz-no-such-tool"`.
- **Mong đợi:** Hiện phần tử `data-test="no-results"` với chữ `"There are no products found."`.
- **Thực tế:** Không có `data-test="no-results"` trong DOM (chỉ có dòng `0 products found for 'zzz-no-such-tool'`).
- **Detected by:** `tests/ui/test_catalog.py::test_search_unknown_keyword_shows_no_results_message`
- **Evidence:** `docs/screenshots/BUG-005.png`, trace trong artifact `report-buggy`
- **Notes:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` cũng đỏ vì lỗi này, tính chung 1 lỗi.

![BUG-005](screenshots/BUG-005.png)

### BUG-006 - Form Liên hệ vẫn báo `"Subject is required"` dù đã chọn Subject

- **Chức năng:** Form Liên hệ (`/#/contact`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Mở `/#/contact`, điền First name, Last name, Email, Message (60 ký tự), chọn Subject `webmaster`.
  2. Đính kèm tệp rỗng `note.txt` (0 byte) và bấm Send.
- **Mong đợi:** Gửi thành công và hiện `"Thanks for your message!"`.
- **Thực tế:** Hiện cảnh báo đỏ `"Subject is required"` (`subject-error`) và không gửi được.
- **Detected by:** `tests/ui/test_contact.py::test_contact_empty_attachment_submits_successfully`
- **Evidence:** `docs/screenshots/BUG-006.png`, trace trong artifact `report-buggy`
- **Notes:** `tests/ui/test_contact.py::test_contact_non_empty_attachment_shows_error` cũng đỏ vì bị `"Subject is required"` chặn khi bấm Send (và trên BUGGY trang còn ghi cho phép tệp `< 500KB` thay vì `0kb`). Tính chung 1 lỗi.

![BUG-006](screenshots/BUG-006.png)

### BUG-007 - Trang giỏ hàng thiếu nút `"Continue Shopping"`

- **Chức năng:** Giỏ hàng (`/#/checkout`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Thêm `"Hammer"` vào giỏ hàng.
  2. Mở `/#/checkout` và tìm nút `"Continue Shopping"`.
- **Mong đợi:** Có nút `"Continue Shopping"` (`data-test="continue-shopping"`) để quay về trang chủ.
- **Thực tế:** Nút không tồn tại trên trang (timeout 30s).
- **Detected by:** `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_home`
- **Evidence:** `docs/screenshots/BUG-007.png`, trace trong artifact `report-buggy`

![BUG-007](screenshots/BUG-007.png)

### BUG-008 - Thanh trượt lọc giá tối đa không gửi request lọc

- **Chức năng:** Bộ lọc khoảng giá
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com`
- **Các bước tái hiện:**
  1. Mở trang chủ BUGGY.
  2. Focus vào nút kéo bên phải của thanh trượt giá và giảm giá trị về `20`.
- **Mong đợi:** Trang gửi request `/products` với điều kiện `between=price,1,20` và cập nhật lưới sản phẩm.
- **Thực tế:** Không có request lọc giá nào được gửi (timeout 30s chờ response).
- **Detected by:** `tests/ui/test_catalog.py::test_filter_price_slider_caps_displayed_prices`
- **Evidence:** `docs/screenshots/BUG-008.png`, trace trong artifact `report-buggy`

![BUG-008](screenshots/BUG-008.png)

## Không tính lỗi (khác môi trường)

| Test đỏ | Hiện tượng trên BUGGY | Lý do |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | `POST /carts` trả `404 Resource not found` | BUGGY không có endpoint API `/carts` |
| `tests/ui/test_auth.py::test_account_page_logged_in_shows_user_menu` | Tự chuyển về trang Login | BUGGY lưu token ở `sessionStorage`, `storage_state` không lưu lại được |
