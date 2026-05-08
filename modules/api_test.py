# modules/api_test.py

import requests

def test_api(url):
    try:
        response = requests.get(url, timeout=3)

        return {
            "status_code": response.status_code,
            "success": response.status_code == 200
        }
    except:
        return {
            "status_code": None,
            "success": False
        }