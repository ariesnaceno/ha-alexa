# Alexa via Emulated Hue (quick, local-only)

Home Assistant pretends to be a **Philips Hue bridge**. Echo devices discover it on
the **local network** and can turn entities on/off and set brightness. No accounts,
no cloud, no public URL — but it **only works at home** (same network as the Echo).

## What you get / limits
- ✅ Free, ~5-minute setup, fully local.
- ✅ "Alexa, turn on/off …", "Alexa, set … to 50%".
- ❌ No remote control (away from home → use the Smart Home Skill instead).
- ❌ On/off + brightness only — no color, locks, climate, scenes.
- ⚠️ Echo devices only reliably discover a Hue bridge on **port 80**, so HA must be
  able to listen on port 80 (see note below).

## Setup

### 1. Add the config
Paste this into `configuration.yaml` (see [configuration.example.yaml](configuration.example.yaml)),
replacing the IP with your HA's LAN IP, then **restart Home Assistant**:

```yaml
emulated_hue:
  host_ip: 192.168.1.10        # <-- your HA's LAN IP
  advertise_ip: 192.168.1.10   # <-- same IP (helps Echo discovery)
  listen_port: 80              # Echo needs port 80
  upnp_bind_multicast: true
  expose_by_default: false     # only expose what you opt in (recommended)
  exposed_domains:
    - light
    - switch
    - fan
```

### 2. Choose what Alexa can see
With `expose_by_default: false`, expose specific entities by adding a customize
attribute (Settings → Devices & Services → Entities → entity → Settings, or in
`customize.yaml`):

```yaml
# customize.yaml
light.living_room:
  emulated_hue: true
switch.coffee_maker:
  emulated_hue: true
  emulated_hue_name: "Coffee"   # optional: the name Alexa hears
```

Restart HA after changes.

### 3. Discover on the Echo
Say **"Alexa, discover devices"** or use the Alexa app → Devices → ➕ → Other.
Your exposed entities appear as Hue lights.

## Port 80 note (important on HAOS)
Echo requires the Hue bridge on **port 80**, but HA's web UI is usually on 8123, and
on some setups port 80 is taken (e.g. an NGINX/SSL-proxy add-on). Options:
- If port 80 is free on the host, the config above works as-is.
- If something already uses port 80, free it up or move that service — Emulated Hue
  must own port 80 for Echo discovery to work.
- Test after restart: visit `http://<HA_IP>:80/description.xml` — you should get a
  Hue bridge description XML.

## Troubleshooting
- **Echo finds nothing:** confirm port 80 is reachable (`description.xml` test above),
  Echo and HA are on the **same subnet/VLAN**, and `upnp_bind_multicast: true`.
- **Some devices missing:** they need `emulated_hue: true` (with `expose_by_default: false`).
- **Renamed device not updating:** remove it in the Alexa app, then re-discover.
