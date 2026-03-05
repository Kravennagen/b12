import json
import hmac
import hashlib
import os
from datetime import datetime
import requests

def main():
    timestamp = datetime.utcnow().isoformat(timespec='milliseconds') + 'Z'
    
    payload = {
        "action_run_link": os.environ['ACTION_RUN_LINK'],
        "email": os.environ['EMAIL'],
        "name": os.environ['NAME'],
        "repository_link": os.environ['REPOSITORY_LINK'],
        "resume_link": os.environ['RESUME_LINK'],
        "timestamp": timestamp
    }
    
    body = json.dumps(payload, separators=(',', ':'), sort_keys=True, ensure_ascii=False).encode('utf-8')
    
    secret = os.environ['SIGNING_SECRET']
    signature = hmac.new(secret.encode('utf-8'), body, hashlib.sha256).hexdigest()
    
    headers = {
        'Content-Type': 'application/json',
        'X-Signature-256': f'sha256={signature}'
    }
    
    response = requests.post('https://b12.io/apply/submission', data=body, headers=headers)
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"\nRECEIPT: {result.get('receipt')}")

if __name__ == '__main__':
    main()
