# toolshop-automation-409

## 28 Test Cases

### UI & Route (18 tests)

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
17. `test_network.py::test_home_without_images_still_lists_products`
18. `test_network.py::test_home_with_empty_product_list_shows_no_results`

### REST API (10 tests)

19. `test_products_api.py::test_products_first_page_has_pagination_and_product_shape`
20. `test_products_api.py::test_search_api_returns_only_matching_names[pliers]`
21. `test_products_api.py::test_search_api_returns_only_matching_names[hammer]`
22. `test_products_api.py::test_search_api_returns_only_matching_names[saw]`
23. `test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
24. `test_products_api.py::test_protected_or_missing_resource_returns_4xx[/users/me-401]`
25. `test_products_api.py::test_protected_or_missing_resource_returns_4xx[/products/does-not-exist-404]`
26. `test_users_api.py::test_register_empty_body_returns_422_with_field_errors`
27. `test_users_api.py::test_users_me_with_token_returns_own_profile`
28. `test_carts_api.py::test_cart_add_product_quantity_two_is_stored`

## Kết quả chạy thực tế

### Toàn bộ 28 test (`pytest -n 2` -> 28 passed)

![Terminal chạy 28 test Sprint 2](docs/screenshots/sprint2-all-terminal.png)

![Báo cáo HTML 28 test Sprint 2](docs/screenshots/sprint2-all-passed.png)

### 10 test API (`pytest -m api -v` -> 10 passed)

![Terminal chạy 10 test API Sprint 2](docs/screenshots/sprint2-api-terminal.png)

![Báo cáo HTML 10 test API Sprint 2](docs/screenshots/sprint2-api-passed.png)
