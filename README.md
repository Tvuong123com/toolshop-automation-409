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

## 31 Test Cases

### UI & Route (19 tests)

1. `test_smoke.py::test_search_pliers_shows_matching_products`
2. `test_smoke.py::test_cart_add_claw_hammer_quantity_three_updates_badge`
3. `test_smoke.py::test_login_invalid_credentials_shows_error`
4. `test_smoke.py::test_contact_empty_form_shows_required_errors`
5. `test_catalog.py::test_search_unknown_keyword_shows_no_results_message`
6. `test_catalog.py::test_sort_by_price_orders_products[price,asc]`
7. `test_catalog.py::test_sort_by_price_orders_products[price,desc]`
8. `test_catalog.py::test_filter_category_hammer_shows_only_hammers`
9. `test_catalog.py::test_filter_price_slider_caps_displayed_prices`
10. `test_catalog.py::test_product_detail_shows_correct_name_and_price`
11. `test_catalog.py::test_footer_github_link_opens_in_new_tab`
12. `test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`
13. `test_cart.py::test_cart_continue_shopping_returns_to_home`
14. `test_auth.py::test_login_empty_form_shows_required_errors`
15. `test_auth.py::test_account_page_logged_in_shows_user_menu`
16. `test_contact.py::test_contact_empty_attachment_submits_successfully`
17. `test_contact.py::test_contact_non_empty_attachment_shows_error`
18. `test_network.py::test_home_without_images_still_lists_products`
19. `test_network.py::test_home_with_empty_product_list_shows_no_results`

### REST API (10 tests)

20. `test_products_api.py::test_products_first_page_has_pagination_and_product_shape`
21. `test_products_api.py::test_search_api_returns_only_matching_names[pliers]`
22. `test_products_api.py::test_search_api_returns_only_matching_names[hammer]`
23. `test_products_api.py::test_search_api_returns_only_matching_names[saw]`
24. `test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
25. `test_products_api.py::test_protected_or_missing_resource_returns_4xx[/users/me-401]`
26. `test_products_api.py::test_protected_or_missing_resource_returns_4xx[/products/does-not-exist-404]`
27. `test_users_api.py::test_register_empty_body_returns_422_with_field_errors`
28. `test_users_api.py::test_users_me_with_token_returns_own_profile`
29. `test_carts_api.py::test_cart_add_product_quantity_two_is_stored`

### BDD (2 tests)

30. `test_cart_flow.py::test_add_products_to_cart_and_verify_price_calculations[Pliers-Pliers-2]`
31. `test_cart_flow.py::test_add_products_to_cart_and_verify_price_calculations[Hammer-Claw Hammer-3]`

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
