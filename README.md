# toolshop-automation-409 — Sprint 2

Nhánh `feature/nhan-sprint2` làm phần nửa đầu Sprint 2: test API, route/mock, data-driven JSON, fixture + marker và 18 test giao diện (tổng 28 test).

## Các hạng mục đã làm

| Hạng mục | Đã làm trên nhánh |
|---|---|
| Test API (3.5) | 10 test trong `tests/api/` dùng `APIRequestContext` (`POST` & `GET`, lỗi `401`/`404`/`422`, JSON contract, Bearer token) |
| Route / Mocking (3.6) | 2 test trong `tests/ui/test_network.py`: chặn tải ảnh và mock danh sách sản phẩm rỗng |
| Data-driven (3.3) | 3 test `parametrize` (đọc `data/search_keywords.json`, lỗi 4xx, sắp xếp giá `asc`/`desc`) |
| Fixture & Marker (3.4) | `conftest.py` (2 scope `session`/`function`, `storage_state`), gắn marker `api`, `ui`, `smoke` |
| Test giao diện (3.2) | 18 test UI phủ 6 nhóm chức năng, kèm test thanh trượt giá, tải tệp 0 byte và mở tab mới GitHub |

## Cài đặt và chạy

```powershell
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
```

```bash
pytest --collect-only -q   # 28 tests
pytest -m api -v           # 10 passed
pytest -m smoke -v         # 4 passed
pytest -n 2                # 28 passed
```

## Danh sách Test Case (28 tests)

### UI & Route (18 tests)

| ID | Nhóm | File & Hàm test | Input | Mong đợi |
|---|---|---|---|---|
| TC-UI-01 | Tìm kiếm (`smoke`) | `test_smoke.py::test_search_pliers_shows_matching_products` | `pliers` | Mọi tên sản phẩm hiện ra chứa `pliers` |
| TC-UI-02 | Sản phẩm (`smoke`) | `test_smoke.py::test_cart_add_claw_hammer_quantity_three_updates_badge` | `Claw Hammer`, SL `3` | Toast thành công, badge giỏ hiện `3` |
| TC-UI-03 | Xác thực (`smoke`) | `test_smoke.py::test_login_invalid_credentials_shows_error` | `nobody-here@example.com` | Hiện `Invalid email or password`, giữ nguyên `/auth/login` |
| TC-UI-04 | Liên hệ (`smoke`) | `test_smoke.py::test_contact_empty_form_shows_required_errors` | *(trống)* | Hiện `Subject is required` và `Message is required` |
| TC-UI-05 | Tìm kiếm | `test_catalog.py::test_search_unknown_keyword_shows_no_results_message` | `zzz-no-such-tool` | Hiện `There are no products found.`, 0 sản phẩm |
| TC-UI-06..07 | Sắp xếp (`parametrize`) | `test_catalog.py::test_sort_by_price_orders_products` | `price,asc`, `price,desc` | Giá trang đầu đúng thứ tự tăng/giảm |
| TC-UI-08 | Bộ lọc | `test_catalog.py::test_filter_category_hammer_shows_only_hammers` | `Hammer` | Mọi sản phẩm hiện ra chứa `hammer` |
| TC-UI-09 | Thanh trượt giá | `test_catalog.py::test_filter_price_slider_caps_displayed_prices` | `max = 20` | `aria-valuenow="20"`, mọi giá <= 20 |
| TC-UI-10 | Sản phẩm | `test_catalog.py::test_product_detail_shows_correct_name_and_price` | `Combination Pliers` | Tên khớp `Combination Pliers`, giá > 0 |
| TC-UI-11 | Tab mới | `test_catalog.py::test_footer_github_link_opens_in_new_tab` | Link GitHub | Tab mới mở đúng repo `practice-software-testing` |
| TC-UI-12 | Giỏ hàng | `test_cart.py::test_cart_line_price_equals_unit_price_times_quantity` | `Claw Hammer`, SL `2` | Tiền dòng = `đơn giá x 2`, đúng tổng giỏ |
| TC-UI-13 | Giỏ hàng | `test_cart.py::test_cart_continue_shopping_returns_to_home` | `Hammer` | Bấm `Continue Shopping` về lại trang chủ |
| TC-UI-14 | Xác thực | `test_auth.py::test_login_empty_form_shows_required_errors` | *(trống)* | Hiện `Email is required` và `Password is required` |
| TC-UI-15 | Tài khoản (`storage_state`) | `test_auth.py::test_account_page_logged_in_shows_user_menu` | `logged_in_page` | Tiêu đề `My account`, menu hiện `QA Bot` |
| TC-UI-16 | Tải tệp lên | `test_contact.py::test_contact_empty_attachment_submits_successfully` | `note.txt` (0 byte) | Hiện `Thanks for your message!` |
| TC-UI-17 | Route | `test_network.py::test_home_without_images_still_lists_products` | Abort ảnh | Vẫn hiện danh sách tên sản phẩm |
| TC-UI-18 | Route | `test_network.py::test_home_with_empty_product_list_shows_no_results` | Mock `EMPTY_PAGE` | Hiện `There are no products found.`, 0 sản phẩm |

### REST API (10 tests)

| ID | Nhóm | File & Hàm test | Input | Mong đợi |
|---|---|---|---|---|
| TC-API-01 | Products | `test_products_api.py::test_products_first_page_has_pagination_and_product_shape` | `page=1` | HTTP 200, đủ khóa phân trang và kiểu dữ liệu sản phẩm |
| TC-API-02..05 | Search (`parametrize` JSON) | `test_products_api.py::test_search_api_returns_only_matching_names` | `pliers`, `hammer`, `saw`, `wrench` | HTTP 200, mọi tên trả về chứa từ khóa |
| TC-API-06..07 | Lỗi 4xx (`parametrize`) | `test_products_api.py::test_protected_or_missing_resource_returns_4xx` | `/users/me`, `/products/does-not-exist` | Trả về `401` và `404` |
| TC-API-08 | Users (422) | `test_users_api.py::test_register_empty_body_returns_422_with_field_errors` | `data={}` | HTTP `422`, có lỗi `email` và `password` |
| TC-API-09 | Users (Token) | `test_users_api.py::test_users_me_with_token_returns_own_profile` | `auth_headers` | HTTP `200`, đúng `email` của `test_user` |
| TC-API-10 | Carts (`POST` + `GET`) | `test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | `new_cart`, SL `2` | Tạo giỏ `201`, lưu đúng 1 dòng với `quantity == 2` |

## Kết quả chạy thực tế

### Toàn bộ 28 test (`pytest -n 2` -> 28 passed)

![Terminal chạy 28 test Sprint 2](docs/screenshots/sprint2-all-terminal.png)

![Báo cáo HTML 28 test Sprint 2](docs/screenshots/sprint2-all-passed.png)

### 10 test API (`pytest -m api -v` -> 10 passed)

![Terminal chạy 10 test API Sprint 2](docs/screenshots/sprint2-api-terminal.png)

![Báo cáo HTML 10 test API Sprint 2](docs/screenshots/sprint2-api-passed.png)
