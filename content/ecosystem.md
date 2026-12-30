---
title: The Ecosystem
draft: false
updated: 2026-12-30
kicker: Living reference
banner: img/homelab-ecosystem.png
summary: >-
  How everything I'm building fits together, and around me. Kept up to date as
  the pieces change.
intro: >-
  Every project on this site started as a solution to one small problem of mine.
  Over time, they started leaning on each other, and now it feels less like a
  pile of point solutions and more like a system I live in. This page is the
  map.
layers:
  - title: Frontline
    note: The parts I use frequently
    items:
      - need: Keep my habits honest
        project: dailies
        text: >-
          Reminders, streaks and a nudge when I slip. Lives entirely on my
          phone.
      - need: Watch something tonight
        project: media-stack
        text: Our own movies and shows, on any screen in the house.
      - need: Ask where the money went
        project: data-platform
        text: Bank exports in, plain English answers out.
      - need: Find that thing I saved
        project: second-brain
        text: Notes and articles that file themselves into a wiki.
  - title: What they share
    note: Built once, used by everything
    items:
      - need: Ask anything, privately
        name: Local AI
        status: Live
        text: Open models on my own GPU, with a chat page on my phone.
      - need: Open the right app
        name: Homepage
        status: Live
        url: /projects/homelab-expansion/
        text: One page for every app, and one for how the servers are doing.
      - need: Know when something breaks
        project: monitoring
        text: Watches every app, plus a Raspberry Pi that watches the watcher.
  - title: What it all stands on
    note: The boring part that makes the rest possible
    items:
      - need: Somewhere to run it
        project: homelab
        text: The first server, and the platform every app is built on.
      - need: Somewhere to fall back to
        project: homelab-expansion
        text: A second server. Each one keeps the other's backups.
      - need: A private way in
        name: Tailscale
        status: Live
        text: Our devices and servers on one private network. No open ports.
      - need: A safe way to change it
        name: Vibe coding, on a leash
        status: Live
        url: /writing/vibe-coding-on-a-leash/
        text: >-
          Claude opens a pull request, I review & approve it and the server
          applies it.
  - title: What's coming
    note: Not built yet
    items:
      - need: A home for my own apps
        name: Custom apps
        status: Next
        text: The first ones land on the second server.
      - need: Think out loud in the car
        name: Car notes
        status: Planned
        text: A drive's worth of talking becomes one more source for the wiki.
      - need: Lights that work offline
        name: Home Assistant
        status: Planned
        text: Local smart home control, once the smart switches are in.
---
## How the pieces feed each other

The easiest way to explain a system is to follow something through it.

### Follow an article I saved

I clip it from my browser. Syncthing carries it to the server, where the wiki agent reads it and proposes which pages to update. I approve, and the new pages sync back to my phone. The next time I wonder what I thought about something, it's already written down & linked to everything else I know about it. 

### Follow a bank export

I drop the file into the uploader. Account numbers get masked and duplicates get skipped before a single row lands in Postgres. Then I ask a question in plain English, and a model running on my own GPU writes the SQL and answers. Nothing leaves the house. 

### Follow a new idea

It starts as a chat with Claude and turns into a pull request. I merge it from my phone, and within five minutes the server has picked it up. It gets a tile on the homepage, a check in monitoring and a spot in that night's backup. That loop is the reason this keeps growing. 

## Under the hood

<a class="screen" href="/img/homelab-ecosystem.png" target="_blank" rel="noopener"><img src="img/homelab-ecosystem.png" alt="Architecture diagram. Phones, PC, TVs and tablets connect over home Wi-Fi or Tailscale, GitHub is pulled every five minutes, a Raspberry Pi checks both servers and alerts go to Discord. PVE1 runs the apps and the Datacenter Manager. PVE2 is reserved for custom apps and Home Assistant. Each server backs up to the other nightly."></a>

| Where | What | Made of | Status |
|---|---|---|---|
| PVE1 | Media | Jellyfin, Sonarr, Radarr, Bazarr | Live |
| PVE1 | Local AI | Ollama, Open WebUI, SearXNG | Live |
| PVE1 | Data | Postgres, tables as code, uploader, AI tools | In progress |
| PVE1 | Notes | Obsidian vault, Syncthing, wiki agent | In progress |
| PVE1 | Core | GitOps sync, Homepage, Uptime Kuma, Datacenter Manager | Live |
| PVE2 | Backups | PVE1's containers, databases and notes, every night | Live |
| PVE2 | Custom apps | My own tools, starting with a reusable template | Next |
| PVE2 | Home Assistant | Smart switches, automations | Planned |
| Pi | Watchdog | Pi-hole, a small script and Discord alerts | Live |
| Phone | Dailies | React Native, all data on the device | Live |

## House rules

Everything above follows the same handful of rules, which is most of why it works as one thing.

1. **Nothing is open to the internet.** If a device isn't on our private network, there's nothing for it to find.
2. **The repo is the truth.** If it's running, it's written down. If a server died tomorrow, the instructions to rebuild it wouldn't die with it.
3. **I approve every change.** Claude does the typing. The merge button is mine.
4. **Sensitive data stays home.** Our finances never leave the house. When something does need a cloud model, like the wiki agent today, I choose what it gets to read.
5. **Use what's in the house.** Old PCs, an old GPU and a tiny Raspberry Pi. Nothing gets replaced until it breaks, or a clear case for an upgrade is made.
6. **Everything has to earn its place.** Every app is one more thing to patch, watch and explain.

## What changed lately

- **Dec 29, 2026:** Second server online, backups running in both directions, one screen for both servers and a new homepage. ([Homelab Expansion](/projects/homelab-expansion/))
- **Dec 19, 2026:** The wiki started maintaining itself. ([AI Second Brain](/projects/second-brain/))
- **Dec 11, 2026:** Our finances became something I can ask questions of. ([Finances Bot & Data Platform](/projects/data-platform/))
- **Dec 5, 2026:** Movie nights moved to our own server, and something started watching it. ([Home Media Stack](/projects/media-stack/), [Homelab Monitoring](/projects/monitoring/))
- **Dec 1, 2026:** The platform came to life. ([Homelab](/projects/homelab/))
- **Nov 27, 2026:** Where it all started: a habit tracker on my phone. ([Dailies](/projects/dailies/))
