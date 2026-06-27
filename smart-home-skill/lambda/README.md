# The AWS Lambda proxy

`lambda_function.py` is a thin relay: Alexa → this Lambda → your Home Assistant's
`/api/alexa/smart_home` endpoint. HA does all the real work.

## Deploy
1. AWS Lambda console → set the **region** to match your Alexa account
   (see the [skill guide](../README.md#step-4--match-the-region)) **before** creating.
2. **Create function** → Author from scratch → **Python 3.12** → Create.
3. Copy the contents of `lambda_function.py` into the inline editor → **Deploy**.
4. **Configuration → Environment variables**:
   - `BASE_URL` = `https://YOUR_HA_URL` (no trailing slash) — **required**
   - `DEBUG` = `True` *(optional, temporary — verbose logs; remove when working)*
5. **Add trigger → Alexa Smart Home** → paste your **Skill ID** → Add.
6. Copy the function **ARN** into the skill's **Default endpoint**.

## No extra dependencies
Uses only `urllib3`, which is already in the Lambda Python runtime — nothing to
package or `pip install`. Just paste and deploy.

## Logs
Lambda → **Monitor → View CloudWatch logs**. These show the exact request/response
between Alexa and HA — always check here first when something doesn't work.

## Security notes
- The function requires a **valid TLS certificate** on your HA URL (`CERT_REQUIRED`).
  The Cloudflare named tunnel provides one; self-signed certs are rejected.
- `LONG_LIVED_ACCESS_TOKEN` is only used as a **debug** fallback when `DEBUG` is on.
  In normal operation the token comes from Alexa account linking — never hardcode a
  long-lived token in production.
