---
title: Home Media Stack
order: 3
featured: false
draft: true
kicker: Self-hosted apps
status: Live
status_note: Live · part of the Homelab
notes:
  - Runs on my Homelab
summary: >-
  A private Netflix for the house. Owned media files sit on the server, metadata
  & subtitles are automatically managed, and a properly organized library is
  ready to stream in Jellyfin.
intro: >-
  Two drives of media from my old Windows server, turned into a self-running
  library. Anyone in the house can fire up a movie or show from their device,
  and the stack handles the rest, from searching to subtitles, with the GPU
  transcoding for whatever screen it ends up on.
tags:
  - Jellyfin
  - Docker
  - Bazarr
facts:
  - label: Project Type
    value: Self-hosted media service
  - label: Runs on
    value: Homelab (Proxmox LXC + Docker)
  - label: Stack
    value: Jellyfin | Seerr | *arr | Gluetun
  - label: Timeline
    value: 1 day
skills:
  - Docker Compose
  - Jellyfin
  - Sonarr / Radarr / Prowlarr
  - Gluetun + WireGuard/OpenVPN
  - NVENC transcoding
  - ffmpeg
  - Python scripting
  - ZFS hardlinks
  - GitOps
leaf: a
leaf_flip: false
---
## The problem

<!-- DRAFT (Claude's wording): rewrite in your own voice -->

Before the move, our media lived on two NTFS drives in a Windows box running Plex, with folder names
straight out of whatever release they came from: movies, TV and anime mixed together, duplicates
across both drives. Getting something new meant me sitting at a PC doing it by hand.

I wanted the opposite: my wife picks something on her phone, and a little while later it's in the
library, named properly, with subtitles, playing on the living room TV. No laptop, no me in the loop.

## What we built

<div class="cards" markdown="1">

### Request → watch, hands-off
Seerr is the request app. Sonarr (shows, anime) and Radarr (movies) find releases through Prowlarr,
hand them to qBittorrent, then rename and file the result. Bazarr adds subtitles. Jellyfin plays it.

### Downloads that can't leak
qBittorrent shares the network of a Gluetun VPN container. If the tunnel drops, it simply has no
internet. Gluetun also gets a forwarded port from the VPN and pushes it into qBittorrent on its own.

### GPU transcoding
Jellyfin uses the GTX 1070's NVENC to convert video on the fly for phones, TVs and remote streaming,
shared into the container rather than passed through to a VM.

### A library that sorted itself
A small plan → review → apply script sorted ~2 TB of legacy folders into movies, TV and anime before
any of the apps saw them. Then Sonarr and Radarr took over the cleaned-up library.

</div>

## How it works

Everything is one Docker Compose stack in my homelab repo, deployed by the same pull-request flow as
the rest of the server. All the apps see one `/media` folder inside a single ZFS dataset, with
`torrents/` and `library/` side by side, so moving a finished download into the library is an
instant hardlink rather than a second copy of a 10 GB file.

Phones reach Jellyfin and Seerr over Tailscale with real HTTPS certificates. Nothing is exposed to
the internet, and the VPN credentials live only in a locked settings file on the server.

## Lessons learned

<!-- DRAFT (Claude's wording): rewrite in your own voice -->

1. **"Supported" isn't the same as "works".** The LG TV's Jellyfin app claimed it could play Opus
   audio, which most of the anime uses, and then garbled it. Instead of transcoding every episode,
   a one-off script added an AAC copy of each Opus/FLAC track and kept the originals.
2. **Ask a GPU for only what you need.** Requesting "all" NVIDIA capabilities quietly included the
   display stack, which needs a device a headless server doesn't have. `compute,video,utility` was
   enough for transcoding.
3. **Read the renewal price.** The VPN I picked first was cheap for year one and much pricier after,
   with no port forwarding. Switching to one that renews at the same price and forwards ports cost one
   config change.
4. **Error messages are usually honest.** Every VPN hiccup (an empty port-forwarding username, a stale
   server list, a 403 from qBittorrent) was spelled out in the container logs. Reading them line by
   line beat guessing every time.
5. **Make the first run safe.** The library sorter only wrote a plan file until I'd reviewed it, and a
   ZFS snapshot from that morning was the undo button. Moving 2 TB felt low-stakes because of that.
