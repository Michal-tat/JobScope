import http.client
import os
from dotenv import load_dotenv

load_dotenv()

host = 'pl.jooble.org'
key = os.getenv("API_KEY")

connection = http.client.HTTPSConnection(host)
#request headers
headers = {"Content-type": "application/json"}
#json query
body = '{ "keywords": "it", "location": "Warszawa"}'
connection.request('POST','/api/' + key, body, headers)
response = connection.getresponse()
print(response.status, response.reason)
print(response.read())