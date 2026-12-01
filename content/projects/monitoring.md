---
title: Homelab Monitoring
order: 4
featured: false
draft: true
kicker: Infrastructure
status: Live
status_note: Live · part of the Homelab
notes:
  - Runs on my Homelab + a Pi Zero W
summary: >-
  Two layers of uptime alerts for the homelab: an app-level dashboard on the
  server, and a tiny watchdog on a Raspberry Pi that notices when the server
  itself goes dark.
intro: >-
  Once downloads and streaming started running unattended, I needed to know when
  something broke before my wife did. The catch: a monitor living on the server
  can't tell you the server is down. So the watching is split across two machines,
  and both post to a private Discord channel.
tags:
  - Uptime Kuma
  - Raspberry Pi
  - Bash
facts:
  - label: Project Type
    value: Monitoring & alerting
  - label: Hardware
    value: Homelab server + Raspberry Pi Zero W
  - label: Stack
    value: Uptime Kuma | Bash + cron | Discord webhooks
  - label: Timeline
    value: An afternoon
skills:
  - Uptime Kuma
  - Bash
  - cron
  - Discord webhooks
  - Raspberry Pi OS
  - Docker Compose
  - Failure-mode thinking
leaf: c
leaf_flip: true
---
## The problem

<!-- DRAFT (Claude's wording): rewrite in your own voice -->

The homelab went from "thing I tinker with" to "thing the household uses" the day the media stack
started handling requests on its own. That changes the question from *does it work?* to *how do I
find out when it doesn't?*

The obvious answer, a monitoring app on the server, has a blind spot: if the server loses power or
the container crashes, the monitor goes down with it and says nothing. I wanted alerts that still
arrive when the thing being watched is completely gone.

## What we built

<div class="cards" markdown="1">

### App checks on the server
Uptime Kuma runs as one more Docker stack and checks every service each minute: Jellyfin, the
request app, the download apps, the VPN container, local AI and Proxmox itself.

### A watchdog on separate hardware
A ~40-line Bash script on a Raspberry Pi Zero W runs every two minutes and checks the three things the
server can't report about itself: the host, the Docker container, and Uptime Kuma.

### Alerts where I already look
Both post to a private Discord channel through webhooks: 🚨 when something goes down, ✅ when it
recovers. No extra app on my phone.

### Tested by pulling the plug
Stopping the whole Docker container on purpose produced the expected alerts within minutes, then the
recovery messages once it came back.

</div>

## How it works

The Pi was supposed to run Uptime Kuma, until it turned out to be a Zero W: 512 MB of RAM and an
older ARM chip that the Docker image doesn't support. Rather than buy hardware, the job got split.
The heavy, pretty dashboard runs on the server where resources are plentiful; the Pi does the one
thing only an outside observer can do.

The watchdog keeps a tiny bit of state per check: a failure counter and a "down" marker. It only
alerts after two misses in a row, sends one message per outage instead of one every two minutes, and
sends a single "back" message on recovery. The Discord webhook lives in a root-only file on the Pi,
never in the repo.

## Lessons learned

<!-- DRAFT (Claude's wording): rewrite in your own voice -->

1. **A monitor can't report its own death.** Whatever watches the server has to live somewhere else,
   even if that somewhere is a $15 board.
2. **Fit the job to the hardware you have.** The Pi Zero W couldn't run the planned tool, but it was
   plenty for a shell script with `ping` and `curl`.
3. **Design for quiet.** Two-miss thresholds and one alert per outage are what keep alerts worth
   reading. A channel that cries wolf gets muted.
4. **Test the failure, not just the setup.** "The script runs" proves very little; stopping the
   container and watching the alerts arrive proves the whole chain.
5. **Check what actually shipped.** One change got merged a moment before its last commit was pushed,
   so the server deployed half of it. Comparing what was on `main` against what I expected caught it
   quickly; now I check before calling a change ready.
