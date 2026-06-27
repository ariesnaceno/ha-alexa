# Per-client Alexa setup checklist

A repeatable checklist for deploying Alexa control at a client site. Treat this as a
**billable "Voice Control Setup" service** — the homeowner pays you to handle the
AWS/Amazon wiring they'd never want to do themselves.

## Decide the method
- [ ] Client only needs lights/switches at home → **Emulated Hue** (15 min)
- [ ] Client wants full control + away-from-home → **Smart Home Skill**
- [ ] Both (instant local lights + full remote) → do both

## Emulated Hue (local)
- [ ] Confirm Echo(s) and HA are on the same network/VLAN
- [ ] Confirm port 80 is free for HA; add `emulated_hue:` config; restart HA
- [ ] Expose the right entities (`emulated_hue: true`)
- [ ] "Alexa, discover devices"; test on/off + brightness
- [ ] Show the client the working voice commands

## Smart Home Skill (remote)
- [ ] Confirm HA has a **public HTTPS URL** with a valid cert (named-mode tunnel)
- [ ] Add `alexa: smart_home:` filter config; restart HA
- [ ] Create the Alexa Smart Home skill; note the Skill ID
- [ ] Create the AWS Lambda in the **correct region**; set `BASE_URL`; add the trigger
- [ ] Set the skill's Default endpoint = Lambda ARN
- [ ] Configure Account Linking (auth/token URIs, regional Client ID)
- [ ] Link the account in the Alexa app; sign in to HA; authorize
- [ ] Discover devices; test across device types
- [ ] (Optional) set up proactive reporting for live status
- [ ] Remove `DEBUG` from the Lambda env vars

## Handover
- [ ] Document which entities are exposed (and the voice names)
- [ ] Note the account used (client's own Amazon account — never yours)
- [ ] Add it to the client's **Managed Support** plan if they have one

## Notes / gotchas
- The Amazon + AWS accounts should be the **client's own** (especially the Amazon
  account the Echo is signed into). You configure; they own.
- Region mismatch is the #1 cause of "discovery finds nothing."
- Keep one domain with per-client subdomains for the named-mode URLs.
