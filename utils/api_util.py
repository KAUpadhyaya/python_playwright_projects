import base64

from playwright.sync_api import Playwright

API_FOLDER_PATH = "/api/folders"
FOLDER_PAYLOAD = {"title":"test1"}

class APIUtils:
    def __init__(self, playwright: Playwright, baseurl, username, password):
        self.username = username
        self.password = password
        self.baseurl = baseurl
        self.token = base64.b64encode(
            f"{username}:{password}".encode()
        ).decode()
        self.api_request_context = playwright.request.new_context(base_url=self.baseurl, extra_http_headers={
            "Authorization": f"Basic {self.token}",
            "Content-Type": "application/json"
        })

    def createFolder(self):
        folder_detail = {"title": None, "uid": None}
        response = (self.api_request_context
        .post(
            API_FOLDER_PATH,
            data=FOLDER_PAYLOAD
        ))
        try:
            assert response.ok
        except AssertionError:
            print(response.json())

        folder_detail["title"]=response.json().get("title")
        folder_detail["uid"]=response.json().get("uid")
        return folder_detail

    def deleteFolder(self, folder_uid):
        response = (self.api_request_context
        .delete(
            API_FOLDER_PATH+"/"+folder_uid+"/",
            params={"forceDeleteRules":"false"}
        ))
        try:
            assert response.ok
            return response.json().get("message")
        except AssertionError:
            print(response.json())

