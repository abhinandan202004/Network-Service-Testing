from modules.api_test import call_api

def test_api():
    result = call_api("https://jsonplaceholder.typicode.com/posts/1")
    assert result["status_code"] == 200