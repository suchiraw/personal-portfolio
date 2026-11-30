---
title: Vibe coding, on a leash
date: 2026-11-30
summary: How I built my homelab with an AI coding agent, and why the real engineering was the harness around it.
project: homelab
---

I built most of [my homelab](/projects/homelab/) with an AI coding agent. It writes Compose files, scripts and docs far faster than I could. But a model with that much reach into the machine that holds my family's files can't run loose, so the real engineering work was the harness around it.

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
