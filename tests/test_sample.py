import pytest

@pytest.mark.smoke
def test_home_page(start_browser, get_test_data):
    print("*****************    test_home_page")