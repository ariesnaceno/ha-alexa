# Alexa via a custom Smart Home Skill (full, remote)

This is the free equivalent of Nabu Casa's Alexa integration: a private **Alexa
Smart Home skill** that talks to your Home Assistant over the internet. Full device
support (lights, switches, covers, locks, climate, scenes, sensors) and it works
**away from home**.

It takes more setup than Emulated Hue — you create a skill, a tiny AWS Lambda that
forwards Alexa's requests to HA, and link your HA login to the skill. Do it once
per HA instance.

## Requirements
- **HA reachable over public HTTPS** with a valid certificate. The named-mode tunnel
  from [ha-remote-access](https://github.com/ariesnaceno/ha-remote-access) gives you
  exactly this (e.g. `https://home.yourdomain.com`). A self-signed cert will **not**
  work — Alexa requires a real one (Cloudflare provides it).
- A free **Amazon Developer** account — https://developer.amazon.com
- A free **AWS** account — https://aws.amazon.com (Lambda runs in the free tier)
- Your HA region's Alexa endpoint (pick the AWS region to match — see step 4).

> Replace `https://YOUR_HA_URL` below with your real public HA URL everywhere.

---

## Step 1 — Enable Alexa Smart Home in Home Assistant
Add to `configuration.yaml` (see [configuration.example.yaml](configuration.example.yaml)),
then restart HA:

```yaml
alexa:
  smart_home:
    filter:
      include_domains:
        - light
        - switch
        - cover
        - lock
        - climate
        - scene
```
The `filter` controls what Alexa can see. Start small, expand later.

## Step 2 — Create the Alexa skill
1. Go to the [Alexa Developer Console](https://developer.amazon.com/alexa/console/ask)
   → **Create Skill**.
2. Name it (e.g. "My Home"), choose model **Smart Home**, hosting **Provision your own**.
3. Create it. On the skill's build page, **copy the Skill ID** (`amzn1.ask.skill.…`) —
   you'll need it in step 3.

## Step 3 — Create the AWS Lambda (the proxy)
1. In the [AWS Lambda console](https://console.aws.amazon.com/lambda), set the **region**
   to match your Alexa account (step 4) **before** creating the function.
2. **Create function** → Author from scratch → Runtime **Python 3.12** → Create.
3. Paste the code from [`lambda/lambda_function.py`](lambda/lambda_function.py) into the
   editor and **Deploy**.
4. **Configuration → Environment variables** → add `BASE_URL` = `https://YOUR_HA_URL`.
5. **Add trigger** → **Alexa Smart Home** → paste your **Skill ID** from step 2 → Add.
6. Copy the function's **ARN** (top-right, `arn:aws:lambda:…`).

## Step 4 — Match the region
Alexa routes by the user's language. Create the Lambda in the matching AWS region:

| Alexa region | AWS region |
|--------------|-----------|
| English (US/CA), Portuguese (BR) | `us-east-1` (N. Virginia) |
| English/German/French/Italian/Spanish (EU), Hindi | `eu-west-1` (Ireland) |
| Japanese, English (AU) | `us-west-2` (Oregon) |

(Most Philippine/US Amazon accounts use English US → `us-east-1`.)

## Step 5 — Point the skill at the Lambda
Back in the Alexa skill → **Smart Home** → **Default endpoint** → paste the Lambda
**ARN** → Save.

## Step 6 — Account Linking (so the skill can log into your HA)
In the skill → **Account Linking**, set:

| Field | Value |
|-------|-------|
| Authorization URI | `https://YOUR_HA_URL/auth/authorize` |
| Access Token URI | `https://YOUR_HA_URL/auth/token` |
| Client ID | `https://pitangui.amazon.com/` (US) · `https://layla.amazon.com/` (EU) · `https://alexa.amazon.co.jp/` (FE) |
| Client Secret | any non-empty value, e.g. `notused` |
| Authentication Scheme | Credentials in request body |
| Scope | add `smart_home` |

Save. (HA recognises the Amazon Client ID as the redirect — that's why the exact
value matters per region.)

## Step 7 — Link and discover
1. Open the **Alexa app** → **More → Skills & Games → Your Skills → Dev** → your skill →
   **Enable / Link Account** → you'll be sent to your HA login → sign in → authorize.
2. Run device discovery → your filtered HA entities appear in Alexa.
3. Test: *"Alexa, turn on the living room light."*

---

## Optional — Proactive state reporting
To have HA push state changes to Alexa (so the app shows live status), create a
**Login with Amazon** security profile and add `client_id` + `client_secret` to the
`alexa.smart_home` config. See HA's docs:
https://www.home-assistant.io/integrations/alexa.smart_home/

## Troubleshooting
- **"Unable to link"** → the Authorization/Token URIs must be your real public HTTPS
  URL and reachable from the internet (test in a browser). Cert must be valid.
- **Discovery finds nothing** → Lambda `BASE_URL` wrong, region mismatch (step 4), or
  the `filter` excludes everything. Check the Lambda's CloudWatch logs.
- **403 / INVALID_AUTHORIZATION_CREDENTIAL** → re-link the account in the Alexa app.
- **Always read Lambda logs** (CloudWatch) first — they show exactly what HA returned.

> 📋 Per-client deployment steps: [../client-checklist.md](../client-checklist.md)
