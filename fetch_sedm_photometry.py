import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FRITZ_API_KEY")
BASE_URL = os.getenv("FRITZ_URL")

def get_sedm_photometry():
    resp = requests.get(
        f"{BASE_URL}/photometry",
        params={"instrumentIDs": 2},
        headers={"Authorization": f"token {API_KEY}"}
    )
    data = resp.json()["data"]
    return data

if __name__ == "__main__":
    photometry_data = get_sedm_photometry()
    print(photometry_data)