# AI Megabase uploader (personal tool)

Command-line scripts that the owner of the YouTube channel **AIメガベース** ([YouTube channel](https://www.youtube.com/channel/UChCq3HpUdkAoOvltyEwG3-g)) uses on their own PC to publish the daily episodes of the series.

- `upload.py` — uploads one finished video to the owner's own channel (YouTube Data API v3, resumable `videos.insert`), as private with a scheduled `publishAt`.
- `yt.py` — OAuth 2.0 (installed app + PKCE) of the channel owner, token kept on the owner's PC; small helpers (`videos.update` for descriptions, statistics).
- After upload, the owner adds 4-language titles/descriptions, captions (`captions.insert`), thumbnails (`thumbnails.set`) and playlist items.

Only the channel owner uses this tool. No data of other YouTube users is accessed or stored.

- **Privacy Policy:** [PRIVACY.md](PRIVACY.md)
- **Terms of Service:** [TERMS.md](TERMS.md)
- Contact: aimegabase@gmail.com

Powered by YouTube API Services.
