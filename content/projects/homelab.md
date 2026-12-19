---
title: Homelab
order: 1
featured: true
draft: false
date: 2026-12-05
kicker: Infrastructure
status: In progress
status_note: In progress | 3 of 7 milestones done, 2 underway
notes:
  - Config repo is private
summary: >-
  An old gaming PC rebuilt as a private cloud: Proxmox, ZFS, local AI on a GTX
  1070, deployed by GitOps.
intro: >-
  An old gaming PC collecting dust in the basement, rebuilt as a private cloud
  for my household: storage, media, notes, a SQL database, local AI and personal
  app backends. It's reachable only from our phones, co-built with a coding AI
  agent, and every change ships through a pull request.
tags:
  - Proxmox
  - Docker
  - Ollama
  - Postgres
facts:
  - label: Project Type
    value: Multi-Layer Infrastructure
  - label: Hardware
    value: i5-9400F | GTX 1070 | 32 GB RAM
  - label: Platform
    value: Proxmox VE | Docker | ZFS
  - label: Timeline
    value: Nov 2026 -- ongoing
gallery:
  - caption: Architecture
    image: img/homelab-architecture.png
    style: wide
skills:
  - Proxmox VE
  - LXC
  - Docker Compose
  - GitOps
  - ZFS
  - Tailscale
  - systemd
  - Bash
  - NVIDIA drivers
  - Ollama
  - PostgreSQL
  - Syncthing
  - Uptime Kuma
  - Linux
  - AI-assisted development
leaf: d
leaf_flip: true
---
## The problem

On one hand, I had a 7-year-old gaming PC that was sitting idle in the basement for a year after we moved into our new home. On the other, I noticed our media, notes and data lived on scattered drives and cloud services. As I started to get a firmer grasp on vibe coding via work, I wanted one place for storage, media, local AI and backends for personal apps I intended to start tinkering with. Only my phone and my wife's should be able to reach it from outside of the house, it should be manageable without walking downstairs, and it had to be safe to break things on as a place for me to learn new skills.

On the metaphorical third hand, I estimated that I would need at least a few weeks of hardcore sysadmin-level studying in order to bring my knowledge across all of these platforms & services to a depth needed to stand up the vibe coder's dream playground I wanted. 

*"**How might I** find a way to use the AI tooling I have access to in a way that accelerates my build, while also mitigating risks/tradeoffs?"*

## What we built

<div class="cards" markdown="1">

### Infrastructure as code
Everything on the server is defined in one Git repo. Changes go through a pull request, and the server pulls and applies them itself.

### Private by default
No open ports. Phones connect over a Tailscale mesh with HTTPS certificates, and secrets never touch Git.

### Local AI on an 8 GB GPU
Open models via Ollama with a chat UI on my phone, plus private web search through self-hosted SearXNG. These LLMs can process the most sensitive data we want, inside our walls.

### Storage that forgives
A ZFS mirror with automatic snapshots, migrated from two NTFS drives without losing the existing media library.

### Watched from two places
App checks on the server, plus a Raspberry Pi watchdog that notices when the whole server goes dark. Disk health, pool space and failed database schema changes alert to Discord too.

### A dashboard that explains itself
One home page with a tile for every app, live CPU, RAM and GPU use from the host, and a storage view of pool health, disk SMART status and what's filling each folder.

</div>

## What runs on it

The homelab is the platform; these are the projects living on it so far.

<a class="callout" href="/projects/media-stack/"><span class="label">Project</span><strong>Home Media Stack</strong><span>A private Netflix for the house, with GPU transcoding and subtitles handled for us →</span></a>

<a class="callout" href="/projects/monitoring/"><span class="label">Project</span><strong>Homelab Monitoring</strong><span>Two layers of uptime alerts, including one that survives the server dying →</span></a>

<a class="callout" href="/projects/data-platform/"><span class="label">Project</span><strong>Finances Bot & Data Platform</strong><span>Tables as code, masked uploads and a local model that answers money questions →</span></a>

<a class="callout" href="/projects/second-brain/"><span class="label">Project</span><strong>AI Second Brain</strong><span>An Obsidian wiki that an AI agent keeps organized, built on Andrej Karpathy's LLM Wiki pattern →</span></a>

## How it works

Proxmox runs on the box. Docker lives in one unprivileged LXC container with the GTX 1070 shared into it, so the CPU without integrated graphics keeps a working host console and no single-GPU passthrough is needed. Each service is a Docker Compose stack in its own folder.

Every app publishes only on the server's home-network address, and Tailscale serves the same ports to our phones with HTTPS certificates, so nothing listens on the public internet.

Deployment is deliberately boring and deterministic: a systemd timer runs a short shell script every five minutes that fetches `main`, resets to it and runs `docker compose up` for each stack, using secrets that exist only on the server. I chose a script I can read in one sitting over a GitOps tool, and that choice also made the AI workflow below safe.

I built most of this with an AI coding agent, kept on a short leash: the repo is its only access, and every change is a pull request I review.

<a class="callout" href="/writing/vibe-coding-on-a-leash/"><span class="label">Writing</span><strong>Vibe coding, on a leash</strong><span>How the harness around the agent became the real engineering work →</span></a>

## Roadmap

Seven milestones, each with a concrete "done when" test.

| # | Milestone | Status |
|---|---|---|
| 01 | Foundation: Proxmox, ZFS, Tailscale, GitOps, snapshots and backups | Done |
| 02 | Media + monitoring: Jellyfin library, GPU transcoding, subtitles, uptime alerts | Done |
| 05 | Local AI: Ollama, Open WebUI, private web search | Done |
| 04 | Data platform: Postgres, tables as code, masked uploads, local AI over the data | In progress |
| 03 | Second brain: an AI-maintained Obsidian wiki, later fed by voice notes from the car | In progress |
| 06 | Custom apps: a reusable template, first app by mid-January | Next |
| 07 | Home Assistant: local smart-home control that works offline, once the smart switches are in | Planned |

## Lessons learned

1. **Old GPUs have a driver ceiling.** Pascal cards top out at NVIDIA's 580 branch, so on a new kernel the driver has to be built with DKMS. I kept an older kernel ready as a fallback.
2. **Small models need guardrails.** With native tool calling, 8B models picked the wrong tools, and web results overflowed the default 4K context. Letting the UI run the search and raising context to 16K fixed both.
3. **Order work around constraints.** While the ZFS mirror spent hours resilvering, I built local AI first because it runs on the SSD and GPU, not the disks. Even planned MVPs can and should be done out of order if the moment calls for it.
4. **Write it down as you go.** A runbook of every manual step and a log of every design decision made a full wipe and rebuild repeatable, and easy to hand to a collaborator, human or AI agent.
5. **Bind ports on purpose.** Publishing an app on every network interface let Docker and Tailscale fight over the same port, which showed up as baffling SSL errors on my phone. Binding every app to the home-network address alone ended it.
6. **Unprivileged means unprivileged.** A database crash-looped because the container's user couldn't read config files from the repo. The fix was one permission change in the deploy script, but finding it meant reading logs instead of guessing.
7. **`latest` isn't a plan.** My deploy only pulls an image the first time, so containers quietly fall behind on fixes. Pinned versions with update PRs are next.
8. **Cut what doesn't earn its place.** I installed a BI tool and removed it a day later. Every service is something to patch, monitor and explain, so each one has to pay rent.
