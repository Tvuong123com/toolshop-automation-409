## Mục tiêu PR

<!-- Mô tả ngắn gọn thay đổi của PR này -->

## Danh sách tự kiểm tra

- [ ] Toàn bộ test chạy xanh trên máy (`pytest -n 2`)
- [ ] Không có `locator(` / `get_by_` trong `tests/`
- [ ] Không có `expect(` / `assert ` trong `pages/`
- [ ] Không có `time.sleep`, `wait_for_timeout`, hay `import requests`
- [ ] Không có URL hard-code hay tài khoản mẫu (`welcome01`, `customer@`, `admin@`)
- [ ] Mọi hàm `def test_` có docstring 3 ý (`Goal / Precondition / Expected`)
- [ ] Không commit `.env`, `test-results/`, hay `report*.html`
