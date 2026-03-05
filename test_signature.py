import json
import hmac
import hashlib
from datetime import datetime

# Test data
timestamp = datetime.utcnow().isoformat(timespec='milliseconds') + 'Z'

payload = {
    "action_run_link": "https://github.com/test/repo/actions/runs/12345",
    "email": "test@example.com",
    "name": "Test Name",
    "repository_link": "https://github.com/test/repo",
    "resume_link": "https://example.com/resume",
    "timestamp": timestamp
}

body = json.dumps(payload, separators=(',', ':'), sort_keys=True, ensure_ascii=False).encode('utf-8')
secret = 'hello-there-from-b12'
signature = hmac.new(secret.encode('utf-8'), body, hashlib.sha256).hexdigest()

print("Payload (compact JSON):")
print(body.decode('utf-8'))
print(f"\nSignature: sha256={signature}")
print(f"\nHeader would be: X-Signature-256: sha256={signature}")

# Verify with known example
test_payload = '{"action_run_link":"https://link-to-github-or-another-forge.example.com/your/repository/actions/runs/run_id","email":"you@example.com","name":"Your name","repository_link":"https://link-to-github-or-other-forge.example.com/your/repository","resume_link":"https://pdf-or-html-or-linkedin.example.com","timestamp":"2026-01-06T16:59:37.571Z"}'
expected_sig = 'c5db257a56e3c258ec1162459c9a295280871269f4cf70146d2c9f1b52671d45'
actual_sig = hmac.new(secret.encode('utf-8'), test_payload.encode('utf-8'), hashlib.sha256).hexdigest()

print(f"\n✓ Signature validation: {'PASS' if actual_sig == expected_sig else 'FAIL'}")
