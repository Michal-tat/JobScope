import http.client
import os
from dotenv import load_dotenv
import json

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

raw = response.read()

print(f"status: {response.status}\nreason: {response.reason}")
raw_dict = json.loads(raw)
type(raw_dict)
# print(raw_dict)
# print("=================================================")

with open("data/raw.json", "w", encoding="utf-8") as file:
    json.dump(raw_dict, file, ensure_ascii=False, indent=2)

print("extraction complete, raw data is put in data/raw.json")