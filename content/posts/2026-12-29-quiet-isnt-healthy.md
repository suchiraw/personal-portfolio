---
title: Quiet isn't the same as healthy
date: 2026-12-29
summary: >-
  I added a second server, better backups, one screen to run it all and a new
  homepage. The best lessons came from the things that looked perfectly fine.
project: homelab
draft: true
---
*My thermostat spent a night impersonating one of my servers. As far as I can tell, my monitoring fell for it.*

A month into [my homelab](/projects/homelab/), one old gaming PC was doing everything: media, notes, a database, local AI & all of the monitoring that watched over it. It worked well enough that I started leaning on it, which is usually when I start wondering what happens when it breaks. So over the holidays I set out to do four things: add a second server, get my backups out of the box they were backing up, manage both machines from one screen and fix a homepage that had gotten out of hand.

All four are up and running. The part worth writing about is how many times something told me it was fine when it wasn't.

## Meet PVE2

The second server is another spare PC I already had. My rule for this project is to use what's in the house, and nothing gets replaced until it breaks.

I was sure I knew what was in it. 16 GB of RAM, a 6 GB graphics card. The hardware check came back with 8 and 3. One of its three drives was also dead, so that got unplugged before we even started.

That's still plenty for its job. The first server, PVE1, keeps the heavy stuff: media, local AI, notes and data. PVE2 gets the custom apps I want to build and eventually Home Assistant, so the house never depends on the machine I like to experiment on.

## Down, but still saying hi

PVE2 was up and running for about half an hour before it froze.

We added a workaround and it froze again. What made this one tricky is *how* it froze: the processor cores went to sleep one at a time and never woke up. The server would still answer a ping, the network version of "you there?", while everything useful on it was completely stuck.

An alert did go out saying its web page was down. Claude told me I could ignore that one. The alert was right, Claude was wrong and I now have a favorite example of why there's a human in this loop.

The culprit turned out to be a known quirk of first-generation Ryzen chips, which can fall into a deep sleep when they're idle and not come back. A BIOS update and two settings fixed it. Then came the most boring test I've ever run: leave it completely alone for 23 hours and see if it's still alive. It was.

## The thermostat with a side hustle

While chasing that freeze, I found something odd in my router: PVE2's address was assigned to a completely different device.

It was my thermostat's gateway. Claude had picked an address for PVE2 without checking whether anything was already using it, and something was. So when the little Raspberry Pi that watches my servers asked "are you there?", the thermostat most likely said yes.

One new address for the gateway later, everybody is who they say they are.

## Backups that moved out

My old setup had snapshots and a weekly copy of my main container. Great for undoing a dumb mistake. Not so great if the server dies, because all of it lived inside that same server.

Now the two servers look after each other. Every night, PVE1 sends its backups to PVE2 and PVE2 sends its own right back. Neither one can delete its own history on the other, so a bad day on one machine can't quietly take its backups along with it.

The bit I like most is the hourly check-in. Each server confirms that its newest backup is recent & passed an integrity check, then reports in. If the report is bad, I get a message. If the report *never shows up*, I also get a message. Silence counts as a failure.

One honest caveat: I haven't restored anything from them yet. That test is on my calendar for Saturday, and until it passes, the old backups stay right where they are.

## One screen for two servers

I didn't want to run two of everything, so the most important thing on my list was managing both servers from one place. There were two ways to get there:

- **A cluster** joins the servers into one system. The catch is that they vote on every change, and with only two voters, losing one means the other can't start or change anything.
- **Proxmox Datacenter Manager** is a separate page that talks to both. If one server goes down, the other carries on without asking permission.

I went with the second. It runs in one small container, and I can get to it from my phone.

## The homepage that paid for itself in an hour

My homepage had grown to 45 tiles, and I had to scroll past a wall of server stats to open an app. So I thought about what I actually use it for, which came down to two things: opening stuff, and finding out where my storage went.

It's now two pages. One is a grid of icons, like the home screen on a phone. The other shows both servers drive by drive, with what's eating the space on each one and the live graphs underneath. It borrows its look from this site, in a much softer green.

The first time I opened it, I sent Claude a screenshot to complain about a stray scroll bar. It spotted what I'd scrolled right past: every single drive said *"Health not reported, 0 °C"*.

The disk health alert we'd set up earlier that same day had been asking the drives the wrong way, getting nothing back and treating that as healthy. A failing drive would have sailed right through. We only caught it because the new page showed the blank instead of a green check. It's fixed now, and a drive that doesn't answer sets off the alert.

Then I looked at the storage bars and found 337 GB of duplicate files left over from when I first moved everything in. Every one of them already had a copy in my library. Gone.

## What I'm taking with me

1. **Ask what an alert does when it hears nothing.** My disk check took no answer as good news. My server check took an answer from the wrong device.
2. **Believe the hardware, not your memory.** Checking took one command. I'd been planning around twice the server I had.
3. **A ping is not a pulse.** Something answering on the network doesn't mean it's doing its job, or that it's even the right something.
4. **Show the blanks.** A dashboard that says "I don't know" is worth more than one that always says "all good".
5. **A backup is a theory until you restore it.** See you Saturday.

A month ago I had one server and I hoped it was fine. Now I have two, and they tell on each other.
