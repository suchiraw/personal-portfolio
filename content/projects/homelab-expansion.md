---
title: Homelab Expansion
order: 7
featured: false
draft: false
date: 2026-12-30
kicker: Infrastructure
status: In progress
status_note: Live
summary: >-
  A second server, backups that live outside the box they protect, one screen to
  run it all and a rebuilt homepage. Most of the lessons came from things that
  looked perfectly fine.
intro: >-
  A month in, one old gaming PC was running my whole homelab. Over the holidays
  my wife gave me a second old box she had lying around. From lemons to
  lemonade, I added a second server, had the two back each other up, put both on
  one screen and rebuilt the homepage. Along the way I learned that quiet isn't
  the same as healthy.
tags:
  - Proxmox
  - Backup Server
  - Datacenter Manager
  - Homepage
thumbnail: img/Gemini_Generated_Image_cb1f22d9f0c8826f.jpeg
facts:
  - label: Project Type
    value: Infrastructure expansion
  - label: New hardware
    value: Ryzen 5 1400 | GTX 1060 | 8 GB RAM
  - label: Stack
    value: Proxmox VE | Backup Server | Datacenter Manager | Homepage
  - label: Timeline
    value: 1 Week
gallery:
  - caption: The new launcher
    image: img/Gemini_Generated_Image_cb1f22d9f0c8826f.jpeg
    style: wide
skills:
  - Proxmox VE
  - Proxmox Backup Server
  - Proxmox Datacenter Manager
  - Backup design
  - Hardware troubleshooting
  - BIOS updates
  - Home networking
  - Monitoring & alerting
  - Dashboard design
  - Bash
  - Python
leaf: a
leaf_flip: true
---
## The problem

A month into [my homelab](/projects/homelab/), one old gaming PC was doing everything: media, notes, a database, local AI & most of the monitoring that watched over it. It worked well enough that I started leaning on it, which is great. One day when we were cleaning out our storage space, my wife found an older PC she hasn't used in a year and decided to donate it to the cause.

*"Normally, I would start with a problem statement and work into the best solution design, then resource acquisition, then build. However, sometimes in life you're given the resources first before you know what problems you're really solving. I chose a simple path here -- **when you're handed lemons, its best to make some lemonade with them**"*

Quickly, I realized the flaws in my original server's design: Backups of my containers sit in the same machine, but on a different drive. Totally fine for rolling back a claude-made-and-i-approved whoopsie, but not great if a power surge takes out the entire box. A value-add way to use the second box should include expanding my playground, while also making it more resilient to failures.

## What we built

<div class="cards" markdown="1">

### A second server
PVE2 is another spare PC. The first server, PVE1, keeps the heavy stuff: media, local AI, notes and data. PVE2 gets the custom apps I want to build and eventually Home Assistant, so the house never depends on the machine I like to experiment on.

### Backups that moved out
Every night, each server sends its backups to the other. Neither one can delete its own history over there, so a hiccup on one machine can't quietly take its backups along with it.

### One screen for both
Proxmox Datacenter Manager shows both servers on one page. It runs in one small container, and I can get to it from my phone via Tailscale.

### A homepage with two jobs
My day one homepage had started to bloat over time with me bolting on monitoring and links to every new thing I stood up. I decided now was a good time to redesign the experience from the ground up as a **one-stop-shop** for my homelab. I went with a simple design: one page for apps & tiles that link out within, and another to monitor just the datapoints i care about from both servers (storage, system utilization & drive health).

</div>

## How it works

**The backups check in, every hour.** Each server confirms that its newest backup is recent & passed an integrity check, then reports to my monitoring. If the report is bad, I get a message. If the report *never shows up*, I also get a message. Silence counts as a failure.

**The servers don't vote.** The other way to get one screen was a cluster, which joins the servers into one system. The catch is that they vote on every change, and with only two voters, losing one means the other can't start or change anything. Datacenter Manager is a separate page that talks to both, so if one goes down, the other carries on without asking permission.

**The homepage answers two questions.** It had grown to 45 tiles, and I had to scroll past a wall of server stats to open an app. So I thought about what I actually use it for: opening stuff, and finding out where my storage went. Everything else moved out of the way. It borrows its look from this site, in a much softer green.

## Down, but still saying hi

PVE2 was up and running for about half an hour before it froze.

We added a workaround and it froze again. What made this one tricky is *how* it froze: the processor cores went to sleep one at a time and never woke up. The server would still answer a ping, the network version of "you good, bro?", while everything useful on it was completely stuck.

An alert did go out saying its web page was down. Claude told me I could ignore that one. The alert was right, Claude was wrong and I now have a fun example of why there's a human in this loop.

The culprit turned out to be a known quirk of first-generation Ryzen chips, which can fall into a deep sleep when they're idle and not come back. A BIOS update and two settings fixed it. Then came the most boring test I've ever run: leave it completely alone for 24 hours and see if it's still alive. It was.

## The thermostat with a side hustle

While chasing that freeze, I found something odd I had set the day before in my router's IP reservations: PVE2's address was assigned to a completely different device.

It was my thermostat's gateway. Claude had picked an address for PVE2 without checking whether anything was already using it (I approved, wrote out the config and didn't think much of it either), and something was. So when the little Raspberry Pi that [watches my servers](/projects/monitoring/) asked "you good?", the thermostat most likely said yes.

One new address for the gateway later, everybody is who they say they are.

## The homepage that paid for itself in an hour

The first time I opened the new homepage, I sent Claude a screenshot to complain about a stray scroll bar. It spotted what I'd scrolled right past: every single drive said *"Health not reported, 0 °C"*.

The disk health alert we'd set up earlier that same day had been asking the drives the wrong way, getting nothing back and treating that as healthy. A failing drive would have sailed right through. We only caught it because the new page showed the blank instead of a green check. It's fixed now, and a drive that doesn't answer sets off the alert.

Then I looked at the storage bars and found 337 GB of duplicate files left over from when I first moved everything in. Every one of them already had a copy in my library. Gone.

Finally, I found a new problem to tackle: the drive i chose to hold all of my docker containers is a samsung 850 EVO with **8.5 years** of power on time. Best to find a plan B there sooner than later, future me.

## What's next

- **Put PVE2 to work:** the first custom app lands there, then Home Assistant once the smart switches are in.
- **Some hardware optimization:** the second box may not be exactly as powerful as I remember, but hopefully a cheap fix with some smart buys on the secondhand market.

## Lessons learned

1. **Ask what an alert does when it hears nothing.** My disk check took no answer as good news. My server check took an answer from the wrong device.
2. **Believe the hardware, not your own memories.** I was sure PVE2 had 16 GB of RAM and a 6 GB graphics card when it was my wife's main PC years ago. The hardware check came back with 8 and 3.
3. **A ping is not a pulse.** Something answering on the network doesn't mean it's doing its job, or that it's even the right something.
4. **Show the blanks.** A dashboard that says "I don't know" is worth more than one that always says "all good".
