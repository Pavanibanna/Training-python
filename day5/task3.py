import requests
URL = 'https://api.github.com/users/hadley/orgs'
r = requests.get(URL)
r.status_code
r.headers['Content-Type']