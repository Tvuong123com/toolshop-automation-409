# BUG_REPORT - Toolshop BUGGY

Một lỗi chỉ được tính khi: **xanh trên PROD, đỏ trên BUGGY**, không phải khác dữ liệu hay môi trường, kèm **bằng chứng** (ảnh chụp hoặc trace), và nêu rõ **kết quả mong đợi** vs **kết quả thực tế**. Nhiều test đỏ vì cùng một nguyên nhân chỉ tính 1 lỗi.

- **Lượt chạy:** Local BUGGY regression (nhánh `feature/nhan-hoan-thien`, bộ test giữ nguyên sau khi 36/36 test đã xanh trên PROD)
- **Lệnh chạy (Windows PowerShell):**
  ```powershell
  $env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
  $env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
  $env:ROUTE_PREFIX="/#"
  pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
  ```
- **Kết quả tổng:** `20 passed, 15 failed, 1 error` (36 test):
  - **7 lỗi thật** phát hiện từ **10 test đỏ** (gộp các test trùng nguyên nhân).
  - **6 test đỏ không tính** do khác môi trường / giao diện phiên bản `sprint5-with-bugs` (liệt kê ở mục cuối).

| Mã | Chức năng | Tiêu đề | Mức độ | Test phát hiện |
|---|---|---|---|---|
| BUG-001 | API Tìm kiếm | `GET /products/search?q=wrench` trả về cả sản phẩm không liên quan | High | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` |
| BUG-002 | Đăng nhập | Form Login trống báo `"Invalid email or password"` thay vì lỗi bắt buộc từng ô | Medium | `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors` |
| BUG-003 | Bộ lọc giá | Thanh trượt giới hạn giá tối đa `$20` vẫn hiển thị sản phẩm giá trên `$20` (`$48.41`) | High | `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20` |
| BUG-004 | Giỏ hàng | Cột thành tiền từng dòng trong giỏ hàng luôn hiển thị `$00.00` | Critical | `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-005 | Chi tiết sản phẩm | Bấm **Add to cart** hiện toast lỗi `"Oeps, something went wrong."` dù giỏ đã tăng | High | `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message` |
| BUG-006 | Điều hướng | Nhãn menu **Contact** trên thanh điều hướng viết sai chính tả thành `"Contakt"` | Low | `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly` |
| BUG-007 | Liên hệ | Đã chọn Subject `"webmaster"` nhưng gửi form vẫn báo `"Subject is required"` | High | `tests/ui/test_contact_account.py::test_contact_attachment_with_content_is_rejected` |

---

## BUG-001 - `GET /products/search?q=wrench` trả về sản phẩm không liên quan

- **Chức năng:** API tìm kiếm sản phẩm (`GET /products/search`)
- **Môi trường:** `https://api-with-bugs.practicesoftwaretesting.com` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Gửi `GET /products/search?q=wrench` tới `API_URL` của BUGGY.
  2. Lấy danh sách `name` trong trường `data` của JSON trả về.
- **Kết quả mong đợi:** Mọi sản phẩm trả về đều thuộc nhóm hoặc có tên liên quan từ khóa `wrench` (như trên PROD).
- **Kết quả thực tế:** API trả về `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` — lẫn cả tua vít và máy cưa đĩa không liên quan đến `wrench`.
- **Test phát hiện:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Bằng chứng:** [`docs/screenshots/BUG-001.png`](screenshots/BUG-001.png)

![BUG-001](screenshots/BUG-001.png)

---

## BUG-002 - Form Login trống báo `"Invalid email or password"` thay vì lỗi bắt buộc

- **Chức năng:** Xác thực người dùng (`/auth/login`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com/#/auth/login` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở trang đăng nhập (`/#/auth/login`).
  2. Để trống cả `Your E-mail *` và `Your password *`.
  3. Nhấn nút **Login**.
- **Kết quả mong đợi:** Hiển thị lỗi validation cho từng trường (`Email is required` và `Password is required`).
- **Kết quả thực tế:** Không hiện `[data-test="email-error"]` hay `[data-test="password-error"]`, form hiển thị khung đỏ `"Invalid email or password"`.
- **Test phát hiện:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`
- **Bằng chứng:** [`docs/screenshots/BUG-002.png`](screenshots/BUG-002.png)

![BUG-002](screenshots/BUG-002.png)

---

## BUG-003 - Thanh trượt giá đặt tối đa `$20` vẫn hiển thị sản phẩm giá vượt `$20`

- **Chức năng:** Bộ lọc khoảng giá trang chủ
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com/#/` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở trang chủ Toolshop.
  2. Focus tay cầm bên phải của thanh trượt **Price Range** (mặc định `100`) và nhấn `ArrowLeft` 80 lần để giảm xuống `20`.
  3. Kiểm tra giá tất cả sản phẩm hiển thị trong lưới kết quả.
- **Kết quả mong đợi:** Thanh nhãn hiển thị `1 - 20` và mọi sản phẩm hiển thị đều có giá `<= $20`.
- **Kết quả thực tế:** Thanh trượt hiển thị `1 - 20` nhưng danh sách vẫn có sản phẩm giá `$48.41` (`[14.15, 12.01, 48.41, 14.24, 9.17, 13.41, ...]`).
- **Test phát hiện:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`
- **Bằng chứng:** [`docs/screenshots/BUG-003.png`](screenshots/BUG-003.png)

![BUG-003](screenshots/BUG-003.png)

---

## BUG-004 - Thành tiền từng dòng trong giỏ hàng luôn hiển thị `$00.00`

- **Chức năng:** Giỏ hàng (`/checkout`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com/#/checkout` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở trang chi tiết **Combination Pliers** (đơn giá `$14.15`), chỉnh số lượng thành `2` và bấm **Add to cart**.
  2. Nhấn biểu tượng giỏ hàng để mở trang `/#/checkout`.
- **Kết quả mong đợi:** Dòng **Combination Pliers** hiển thị `Price = $14.15`, `Quantity = 2`, cột thành tiền dòng (`line-price`) = `$28.30` (`unit * 2`).
- **Kết quả thực tế:** Bảng giỏ hàng hiển thị `Price = $14.15`, `Quantity = 2`, nhưng cột thành tiền dòng hiển thị **`$00.00`** (`cart.line_totals() == [0.0]` thay vì `[28.30]`).
- **Test phát hiện:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`
- **Ghi chú:** Hai test BDD sau cũng đỏ vì cùng nguyên nhân (tính là 1 lỗi):
  - `tests/bdd/test_shopping_bdd.py::test_bdd_search_and_add_to_cart_calculates_line_total[pliers-Combination Pliers-2]` (`[0.0] != [28.30]`)
  - `tests/bdd/test_shopping_bdd.py::test_bdd_search_and_add_to_cart_calculates_line_total[hammer-Claw Hammer-3]` (`[0.0] != [34.44]`)
- **Bằng chứng:** [`docs/screenshots/BUG-004.png`](screenshots/BUG-004.png)

![BUG-004](screenshots/BUG-004.png)

---

## BUG-005 - Bấm **Add to cart** hiện toast lỗi `"Oeps, something went wrong."`

- **Chức năng:** Trang chi tiết sản phẩm (`/product/:id`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com/#/product/...` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở trang chi tiết sản phẩm (ví dụ **Combination Pliers** hoặc **Claw Hammer**).
  2. Chọn số lượng (`1` hoặc `3`) và nhấn nút **Add to cart**.
- **Kết quả mong đợi:** Hiện toast thông báo thành công `"Product added to shopping cart."`.
- **Kết quả thực tế:** Ứng dụng hiện toast lỗi màu đỏ (`bg-danger`) với nội dung **`"Oeps, something went wrong."`** ở góc trên bên phải (sau đó tự biến mất).
- **Test phát hiện:** `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message`
- **Ghi chú:** Test sau cũng đỏ vì cùng toast lỗi này (tính là 1 lỗi):
  - `tests/ui/test_product.py::test_product_add_quantity_three_updates_cart_badge`
- **Bằng chứng:** [`docs/screenshots/BUG-005.png`](screenshots/BUG-005.png)

![BUG-005](screenshots/BUG-005.png)

---

## BUG-006 - Nhãn menu `Contact` trên header viết sai chính tả thành `"Contakt"`

- **Chức năng:** Thanh điều hướng (Header navbar)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com/#/` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở trang chủ Toolshop BUGGY.
  2. Quan sát các mục trên thanh điều hướng đầu trang (`nav-home`, `nav-categories`, `nav-contact`, `nav-sign-in`).
- **Kết quả mong đợi:** Các nhãn đúng chính tả: `Home`, `Categories`, `Contact`, `Sign in`.
- **Kết quả thực tế:** Mục `[data-test="nav-contact"]` hiển thị **`Contakt`** thay vì `Contact`.
- **Test phát hiện:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`
- **Bằng chứng:** [`docs/screenshots/BUG-006.png`](screenshots/BUG-006.png)

![BUG-006](screenshots/BUG-006.png)

---

## BUG-007 - Form Contact luôn báo `"Subject is required"` dù đã chọn giá trị Subject

- **Chức năng:** Trang Liên hệ (`/contact`)
- **Môi trường:** `https://with-bugs.practicesoftwaretesting.com/#/contact` (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở `/#/contact`, điền `First name`, `Last name`, `Email`, chọn Subject `"webmaster"` (`select_option("webmaster")`), nhập `Message` hợp lệ.
  2. Đính kèm tệp `note.txt` có nội dung (khác rỗng) và nhấn **Send**.
- **Kết quả mong đợi:** Chỉ hiện đúng lỗi tệp đính kèm `"File should be empty."`.
- **Kết quả thực tế:** Form báo lỗi **`['Subject is required']`** dù test đã chọn option `"webmaster"`, không kiểm tra được lỗi tệp rỗng.
- **Test phát hiện:** `tests/ui/test_contact_account.py::test_contact_attachment_with_content_is_rejected`
- **Bằng chứng:** [`docs/screenshots/BUG-007.png`](screenshots/BUG-007.png)

![BUG-007](screenshots/BUG-007.png)

---

## Không tính (khác dữ liệu / khác môi trường)

Các test đỏ dưới đây thuộc nhóm khác biệt giữa phiên bản `sprint5-with-bugs` và PROD nên không tính vào số lỗi thật:

| Test đỏ | Phân loại | Lý do chi tiết |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` (ERROR ở fixture setup `new_cart`) | Khác môi trường | `POST https://api-with-bugs.practicesoftwaretesting.com/carts` trả `404 {"message":"Resource not found"}` do backend BUGGY không có endpoint `/carts` như PROD. |
| `tests/api/test_users_api.py::test_register_response_does_not_expose_password` | Khác môi trường | `POST /users/register` trên `sprint5-with-bugs` dùng schema địa chỉ cũ (`address` là chuỗi + `city`/`country` ở top-level) nên payload nested `address: {...}` chuẩn PROD nhận `422` trước khi tạo user. |
| `tests/ui/test_contact_account.py::test_account_logged_in_user_sees_own_name` | Khác môi trường | Sau khi khôi phục `storage_state`, vào `/#/account` trên BUGGY bị console error `ERROR {message: Unauthorized}` và chuyển hướng về `/#/auth/login` do cơ chế lưu phiên khác PROD (API `/users/me` với Bearer token vẫn PASSED). |
| `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_product_list` | Khác môi trường / giao diện cũ | Trang `/#/checkout` của BUGGY không có nút `[data-test="continue-shopping"]` (chỉ có nút `Proceed to checkout`). |
| `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message` | Khác môi trường / giao diện cũ | BUGGY không dùng `[data-test="no-results"]` với câu `"There are no products found."`, mà hiển thị `<p>0 products found for 'zzz-no-such-tool'</p>`. |
| `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` | Khác môi trường / giao diện cũ | Khi mock `/products` trả danh sách rỗng, giao diện BUGGY không render phần tử `[data-test="no-results"]` như PROD. |
