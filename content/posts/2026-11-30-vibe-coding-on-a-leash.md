---
title: Vibe coding, on a leash
date: 2026-11-30
summary: >-
  How I built my homelab with an AI coding agent, and why the actual problem to
  solve was getting a great harness around it.
draft: false
---
I built most of [my homelab](/projects/homelab/) with an AI coding agent. It writes config files, scripts and docs far faster than I could. But any autonomous agent with that much reach into the machine that holds my personal files, runs the services I use daily & sits within my network should not be allowed to do its own thing. I spent a lot more time making sure the core of the design & build anchored to setting up the right harness around the agent -- helpful enough to save me from hours of reading through troubleshooting/config docs, but on short enough of a leash that I approve every change made.

<figure class="illustration" markdown="1">
<div class="frame"><img src="img/llm-harness-agent.png" alt="Sketch: a many-eyed green creature labeled LLM, wearing a smiley-face mask, strapped into a harness. Its tail narrows into a small creature labeled agent, which sprays a rainbow stream of code labeled your code."></div>
<figcaption>The model is the creature, the harness is what keeps it pointed somewhere useful, and the agent is the part that actually ships code. Artist credit: Unknown Reddit User, "AI Shoggoth" Motif </figcaption>
</figure>

<div class="cards" markdown="1">

### The LLM: raw capability
Knows Proxmox, ZFS, Linux and Docker better than I do on day one, and will confidently do the wrong thing if nothing stops it & it isn't asked to explain every step as it goes along.

### The harness: what I built
The repo is its only access, with no SSH and nothing exposed on the network. Every change is a PR I approve from my phone or desktop. Written rules: no open ports, no secrets in Git, all commands I need to execute are explained, and destructive steps are written out for me to run after I check drive serials.

### The agent: what ships
Drafts each change on its own branch, updates the runbook, decision log and architecture page in the same PR, and the server applies it within five minutes of merge.

</div>

The code pours out fast. My job is deciding what's worth building, reading every the "why" behind every command I approve on the agent's behalf, and keeping the harness tight enough that a bad idea dies in review instead of on the server. If a bad idea gets through, I can roll back just that step.

Is this way of working a lot more time consuming on my end versus installing Claude Code with root access on the box? Absolutely, but I think the time spent both teaches me a little bit about the inner workings of home labbing, and protects me from a whole bunch of potential nonsense along the way.
