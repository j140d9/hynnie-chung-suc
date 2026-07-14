import requests


def check_license(key):

    r=requests.get(
        "https://server.com/check",
        params={
            "key":key
        }
    )

    return r.json()