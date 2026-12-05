---
title: Home Media Stack
order: 3
featured: false
draft: false
kicker: Self-hosted apps
status: Live
status_note: Live | part of the Homelab
summary: >-
  A private Netflix for the house. Owned media files sit on the server, metadata
  & subtitles are automatically managed, and a properly organized library is
  ready to stream in Jellyfin.
intro: >-
  Two drives of media from my old Windows server, turned into a self-running
  library. Anyone in the house can fire up a movie or show from their device,
  and the stack handles the rest, from organization to subtitles, with the GPU
  transcoding for whatever screen it ends up on.
tags:
  - Jellyfin
  - Docker
  - Sonarr / Radarr / Bazarr
facts:
  - label: Project Type
    value: Self-hosted media service
  - label: Runs on
    value: Homelab (Proxmox LXC + Docker)
  - label: Stack
    value: "Jellyfin | *arr"
  - label: Timeline
    value: 3 Days
gallery:
  - caption: Rowan Atkinson as Edmund Blackadder - quite the classic
    image: img/media stack.png
    style: wide
skills:
  - Docker Compose
  - Jellyfin
  - Sonarr / Radarr / Bazarr
  - NVENC transcoding
  - ffmpeg
  - Python scripting
  - ZFS hardlinks
  - GitOps
leaf: a
leaf_flip: false
---
## The problem

Before the move, our media lived on two NTFS drives in a Windows box running Plex, with folder names straight out of whatever VHS/DVD/Blu-ray original that they were digitized from: movies and shows mixed together, duplicates across both drives. Quality was all over the place, with a lot of the media lacking subtitles & the metadata sitting totally unmanaged.

I wanted something more streamlined that didn't involve me hand-renaming dozens of files and personal trial-and-error methods to hunt down working subtitles for the entire library.

<em>"2 TB+ of pretty good media sitting unused because the polish isn't there. <strong>How might I</strong> automate the polish without spending hours at the keyboard doing the work myself?"</em>

## What we built

<div class="cards" markdown="1">

### Organize the chaos
Sonarr (shows) and Radarr (movies) manage the library's categorization & organization. Files are then handed off to Bazarr for proper subtitles; finally, Jellyfin plays them on any screen in the house or on the Tailscale network.

### GPU transcoding
Jellyfin uses the GTX 1070's NVENC to convert video on the fly for phones, TVs and remote streaming, shared into the container rather than passed through to a VM.

### Out of the gate - a library that sorted itself
A small plan → review → apply script sorted ~2 TB of legacy folders into movies and TV before any of the apps saw them. Then Sonarr and Radarr took over the cleaned-up library.

</div>

## How it works

Everything is one Docker Compose stack in my homelab repo, deployed by the same pull-request flow as the rest of the server. All the apps (Sonarr, Radarr, Bazarr, Jellyfin) see one `/media` folder inside a single ZFS dataset.

Phones reach Jellyfin over Tailscale with real HTTPS certificates. Nothing is exposed to the internet.

## Lessons learned

1. **"Supported" isn't the same as "works".** The LG TV's Jellyfin app claimed it could play Opus audio, which most of the shows use, and then garbled it. Instead of transcoding every episode, a one-off script added an AAC copy of each Opus/FLAC track and kept the originals.
2. **Ask a GPU for only what you need.** Requesting "all" NVIDIA capabilities quietly included the display stack, which needs a device a headless server doesn't have. `compute,video,utility` was enough for transcoding.
3. **Error messages are usually honest.** Every app hiccup (a timeout, a stale server list, a 403 from anywhere) was spelled out in the container logs. Reading them line by line beat guessing every time.
4. **Make the first run safe.** The library sorter only wrote a plan file until I'd reviewed it, and a ZFS snapshot from that morning was the undo button. Moving 2+ TB felt low-stakes because of that.
