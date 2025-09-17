import requests
import json
import click


@click.commond()



url = "https://api.github.com/user/repos"

payload = json.dumps({
   "name": "test_repo",
   "private": False,
   "auto_init": True
})
headers = {
   'Authorization': 'Bearer {your access_token}',
   'Content-Type': 'application/json'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.json())
