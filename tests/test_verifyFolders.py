import pytest
from playwright.sync_api import Playwright
from pages.login import Login
from utils.api_util import APIUtils

@pytest.mark.smoke
def test_folder_is_displayed_in_Dashboard(playwright: Playwright, start_browser, get_test_data):
    USERNAME = get_test_data['user_credentials']['username']
    PASSWORD = get_test_data['user_credentials']['password']
    BASE_URL = get_test_data['base_url']

    #Create a folder in dashboard using APIs
    from_api_util = APIUtils(playwright, baseurl=BASE_URL, username=USERNAME, password=PASSWORD)

    folderDetails = from_api_util.createFolder()
    title = folderDetails["title"]
    uid = folderDetails["uid"]

    #Run tests in browser
    page = start_browser
    in_login_page = Login(page)
    home_page= in_login_page.login_into_grafana(BASE_URL,USERNAME,PASSWORD)
    home_page.check_if_folder_is_displayed_in_dashboard(title)

    #Delete folder using APIs
    message = from_api_util.deleteFolder(uid)
    assert message == "Folder deleted"

@pytest.mark.sanity
def test_user_can_access_folder(playwright: Playwright, start_browser, get_test_data):
    USERNAME = get_test_data['user_credentials']['username']
    PASSWORD = get_test_data['user_credentials']['password']
    BASE_URL = get_test_data['base_url']

    #Create a folder in dashboard using APIs
    from_api_util = APIUtils(playwright, baseurl=BASE_URL, username=USERNAME, password=PASSWORD)

    folderDetails = from_api_util.createFolder()
    title = folderDetails["title"]
    uid = folderDetails["uid"]

    # Run tests in browser
    page = start_browser
    in_login_page = Login(page)
    home_page = in_login_page.login_into_grafana(BASE_URL, USERNAME, PASSWORD)
    home_page.navigate_into_folder_in_dashboard(title)
    url = home_page.page.url
    assert url.__contains__(uid) == True

    #Delete folder using APIs
    message = from_api_util.deleteFolder(uid)
    assert message == "Folder deleted"