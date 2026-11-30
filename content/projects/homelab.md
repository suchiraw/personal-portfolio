---
title: Homelab
order: 2
kicker: Infrastructure
status: In progress
status_note: In progress · 2 of 7 milestones
notes: [Config repo is private]
summary: "An old gaming PC rebuilt as a private cloud: Proxmox, ZFS, local AI on a GTX 1070, deployed by GitOps."
intro: An old gaming PC in the basement, rebuilt as a private cloud for my household — storage, media, local AI and app backends. It's reachable only from our phones, and every change ships through a pull request.
tags: [Proxmox, Docker, Ollama]
leaf: d
leaf_flip: true
facts:
  - label: Role
    value: Solo — design, build, run
  - label: Hardware
    value: i5-9400F · GTX 1070 · 32 GB
  - label: Platform
    value: Proxmox VE · Docker · ZFS
  - label: Timeline
    value: Nov 2026 — ongoing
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
  - Linux
  - AI-assisted development
---

## The problem

A 7-year-old gaming PC was sitting idle in the basement, while our media, notes and app ideas lived on scattered drives and cloud services. I wanted one place for storage, media, local AI and backends for personal apps. Only our two phones should be able to reach it, it should be manageable without walking downstairs, and it had to be safe to break things on.

## What I built

<div class="cards" markdown="1">

### Infrastructure as code
Everything on the server is defined in one Git repo. Changes go through a pull request, and the server pulls and applies them itself.

### Private by default
No open ports. Phones connect over a Tailscale mesh with HTTPS certificates, and secrets never touch Git.

### Local AI on an 8 GB GPU
Open models via Ollama with a chat UI on my phone, plus private web search through self-hosted SearXNG.

### Storage that forgives
A ZFS mirror with automatic snapshots, migrated from two NTFS drives without losing the existing media library.

</div>

## How it works

Proxmox runs on the host. Docker lives in one unprivileged LXC container with the GTX 1070 shared into it, so the CPU without integrated graphics keeps a working host console and no single-GPU passthrough is needed. Each service is a Docker Compose stack in its own folder.

Deployment is deliberately boring: a systemd timer runs a short shell script every five minutes that fetches `main`, resets to it and runs `docker compose up` for each stack, using secrets that exist only on the server. I chose a script I can read in one sitting over a GitOps tool, and that choice also made the AI workflow below safe.

## Vibe coding, on a leash

I built most of this with an AI coding agent. It writes Compose files, scripts and docs far faster than I could. But a model with that much reach into the machine that holds my family's files can't run loose, so the real engineering work was the harness around it.

<figure class="illustration" markdown="1">
<div class="frame"><img src="img/llm-harness-agent.png" alt="Sketch: a many-eyed green creature labeled LLM, wearing a smiley-face mask, strapped into a harness. Its tail narrows into a small creature labeled agent, which sprays a rainbow stream of code labeled your code."></div>
<figcaption>The model is the creature, the harness is what keeps it pointed somewhere useful, and the agent is the part that actually ships code.</figcaption>
</figure>

<div class="cards" markdown="1">

### The LLM: raw capability
Knows Proxmox, ZFS and Docker better than I do on day one, and will confidently do the wrong thing if nothing stops it.

### The harness: what I built
The repo is its only access, with no SSH and nothing exposed on the network. Every change is a PR I approve from my phone. Written rules: no secrets in Git, and destructive steps are written out for me to run after I check drive serials.

### The agent: what ships
Drafts each change on its own branch, updates the runbook, decision log and architecture page in the same PR, and the server applies it within five minutes of merge.

</div>

The code pours out fast. My job is deciding what's worth building, reading every diff, and keeping the harness tight enough that a bad idea dies in review instead of on the server.

## Roadmap

Seven milestones, each with a concrete "done when" test.

| # | Milestone | Status |
|---|---|---|
| 01 | Foundation: Proxmox, ZFS, Tailscale, GitOps, backups | Nearly done |
| 05 | Local AI: Ollama, Open WebUI, private web search | Done |
| 02 | Media: Jellyfin and request flow, Pi-hole DNS, uptime alerts | Next |
| 03 | Voice → Obsidian: car dictation becomes a Markdown note | Planned |
| 04 | Data platform: Postgres + pgvector, DuckDB + dbt, masked uploads, Metabase | Planned |
| 06 | Custom apps: a reusable template, starting with a job-hunt helper | Planned |
| 07 | Home Assistant: local smart-home control that works offline | Planned |

## Lessons learned

1. **Old GPUs have a driver ceiling.** Pascal cards top out at NVIDIA's 580 branch, so on a new kernel the driver has to be built with DKMS. I kept an older kernel ready as a fallback.
2. **Small models need guardrails.** With native tool calling, 8B models picked the wrong tools, and web results overflowed the default 4K context. Letting the UI run the search and raising context to 16K fixed both.
3. **Order work around constraints.** While the ZFS mirror spent hours resilvering, I built local AI first because it runs on the SSD and GPU, not the disks.
4. **Write it down as you go.** A runbook of every manual step and a log of every design decision made a full wipe and rebuild repeatable, and easy to hand to a collaborator.
