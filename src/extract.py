import http.client
import os
from dotenv import load_dotenv
import json

MAX_PAGES = 30

load_dotenv()

host = 'pl.jooble.org'
key = os.getenv("API_KEY")
headers = {"Content-type": "application/json"}

connection = http.client.HTTPSConnection(host)

all_jobs = []

#query with pagination
page = 1
while page <= MAX_PAGES:
    payload = { "keywords": "data engineer", "location": "Warszawa", "page": page, "ResultOnPage": 100}
    body = json.dumps(payload)
    connection.request('POST','/api/' + key, body, headers)
    response = connection.getresponse()
    raw = response.read()
    if response.status != 200:
        raise RuntimeError(f"{response.status}: {page}")
    raw_dict = json.loads(raw)
    if not raw_dict["jobs"]:
        break
    all_jobs.extend(raw_dict["jobs"])
    page += 1


if len(all_jobs) < raw_dict["totalCount"]:
    print(f"warning: didn't fetched all available jobs")

result = {"totalCount": raw_dict["totalCount"], "jobs": all_jobs}

print(f"status: {response.status}\nreason: {response.reason}")

print(f"total jobs available to fetch: {raw_dict["totalCount"]}")
print(f"fetched {len(all_jobs)} jobs")

with open("data/raw.json", "w", encoding="utf-8") as file:
    json.dump(result, file, ensure_ascii=False, indent=2)

print("extraction complete, raw data is put in data/raw.json")