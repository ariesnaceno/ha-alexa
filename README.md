# HA Alexa (free, no Nabu Casa)

Connect **Amazon Alexa** to Home Assistant **without a Nabu Casa subscription** —
say *"Alexa, turn on the living room lights"* and have it control HA.

There are two free ways to do it. Pick based on what the client needs:

| | **Emulated Hue** | **Smart Home Skill** |
|--|------------------|----------------------|
| Setup effort | ⭐ Easy (one config block) | 🔧 Involved (AWS + Amazon dev console) |
| Works away from home? | ❌ Local network only | ✅ Yes (uses a public HTTPS URL) |
| Device types | Lights, switches, fans (on/off + brightness) | Lights, switches, covers, locks, climate, scenes, sensors… |
| Accounts needed | None | Amazon Developer + AWS (both free tier) |
| Public URL needed? | No | **Yes** — e.g. the named-mode tunnel from [ha-remote-access](https://github.com/ariesnaceno/ha-remote-access) |
| Best for | "Just turn my lights on/off with the Echo in the room" | A full Alexa experience that works anywhere |

➡️ **[Emulated Hue setup](emulated-hue/README.md)** — start here if you just want quick local control.

➡️ **[Smart Home Skill setup](smart-home-skill/README.md)** — the full, remote-capable integration.

> 💡 You can run **both**: Emulated Hue for instant local lights, and the Smart
> Home Skill for everything else / away-from-home.

## How they compare to Nabu Casa
Nabu Casa's Alexa integration is the **Smart Home Skill**, pre-built and hosted so
you skip the AWS/Amazon setup. These methods do the same thing for free — you just
do the wiring once. For an installer, that wiring is a **billable one-time service**
(see [client-checklist.md](client-checklist.md)).

## License
MIT — see [LICENSE](LICENSE).
