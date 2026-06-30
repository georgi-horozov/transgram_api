import requests

# ==================== КОНФИГУРАЦИЯ ====================
BASE_URL = "http://localhost:8000"

CREDENTIALS = {
    "username": "horozov.g@abv.bg",
    "password": "Djangorest@2027",
}

# ======================================================


def login(username, password):
    url = f"{BASE_URL}/login/"
    response = requests.post(url, json={"username": username, "password": password})
    response.raise_for_status()
    print("✅ Логин успешен!")
    return response.json()


def get_jwt(username, password):
    url = f"{BASE_URL}/api/accounts/jwt/create/"
    response = requests.post(url, json={"email": username, "password": password})
    print(response.json())
    response.raise_for_status()
    token = response.json().get("access")
    print(f"✅ JWT Token: {token}")
    return token


def get_documents(token):
    url = f"{BASE_URL}/apidocs/documents/"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    print("✅ Документи:")
    for doc in response.json():
        print(doc)
    return response.json()


def add_document(
    token, reference, invoice_path=None, cmr_path=None, additional_doc_path=None
):
    url = f"{BASE_URL}/apidocs/documents/"
    headers = {"Authorization": f"Bearer {token}"}

    data = {"reference": reference}
    files = {}

    if invoice_path:
        files["invoice"] = open(invoice_path, "rb")
    if cmr_path:
        files["cmr"] = open(cmr_path, "rb")
    if additional_doc_path:
        files["additional_document"] = open(additional_doc_path, "rb")

    response = requests.post(url, data=data, files=files, headers=headers)
    response.raise_for_status()
    print("✅ Документ добавен:")
    print(response.json())
    return response.json()


if __name__ == "__main__":
    # 1. Вземи JWT токен
    token = get_jwt(CREDENTIALS["username"], CREDENTIALS["password"])

    # 2. Вземи всички документи
    get_documents(token)

    # 3. Добави документ (файловете са опционални)
    add_document(
        token,
        reference=515269,
        # invoice_path="path/to/invoice.pdf",
        # cmr_path="path/to/cmr.pdf",
        # additional_doc_path="path/to/doc.pdf",
    )
