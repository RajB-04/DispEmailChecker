import requests

def is_disposable(email):
    url = f"https://open.kickbox.com/v1/disposable/{email}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data.get("disposable", False)
    except requests.RequestException as e:
        print(f"Error checking email: {e}")
        return False





# print(is_disposable("doraleayay12@gmail.com"))

if __name__ == "__main__":
    email = "no-reply@spotify.com"
    print(f"Checking if the email is disposable: {email}")
    result = is_disposable(email)
    print(f"Is disposable? {result}")
