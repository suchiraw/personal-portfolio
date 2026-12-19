---
title: AI Second Brain
order: 6
featured: false
draft: false
kicker: Knowledge & Context
status: In progress
status_note: In progress | part of the Homelab
notes:
  - Pattern by Andrej Karpathy
summary: >-
  A personal wiki that maintains itself. I drop in notes, articles and
  documents, and an AI agent on the homelab files each one into linked Obsidian
  pages. Built on Andrej Karpathy's LLM Wiki pattern.
intro: >-
  Everything I save ends up in a pile: articles to come back to, half-formed
  ideas, docs, life admin. Following Andrej Karpathy's LLM Wiki pattern, an AI
  agent on my homelab now reads each thing I save and folds it into an Obsidian
  wiki about my life (people, projects, areas and ideas), linked and kept
  current. I read it on my phone; the agent does the filing.
tags:
  - Obsidian
  - Gemini CLI
  - Syncthing
links:
  - label: Karpathy's LLM Wiki pattern ↗
    url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
facts:
  - label: Project Type
    value: Personal knowledge base
  - label: Pattern
    value: Andrej Karpathy's LLM Wiki
  - label: Stack
    value: Obsidian | Syncthing | Gemini CLI | Git
  - label: Runs on
    value: Homelab
gallery:
  - caption: Knowledge Graph Visualized
    image: img/9da4cf8f-97d0-4c17-a55f-7079d1c489a3.png
    style: wide
skills:
  - Obsidian
  - Syncthing
  - Gemini CLI
  - Agent instructions (AGENTS.md)
  - Prompt design
  - Docker
  - Pandoc
  - Knowledge management
leaf: b
leaf_flip: true
---
## The problem

I save things constantly. Articles I mean to come back to, notes on ideas, docs for the homelab, life admin. They land in different folders, or a mess of a google drive and never talk to each other, so the useful part (how this connects to that, what I already decided, what's still open) lives only in my head. And every time I asked an AI to help me think something through, I started by re-explaining my life from scratch.

*"**How might I** turn everything I save into something that organizes itself, so the answer to 'what was my take about that?' is already written down, organized and available to my AI agents? Oh, I'm also not interested in writing everything down myself -- so my agents will need to do some heavy lifting there too"*

## Credit where it's due

The core idea here is **Andrej Karpathy's**. He shared it as an "idea file" for the [LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), meant to be handed to an AI agent that then builds a version with you. Everything below stands on it:

- **Compile once, keep it current.** Rather than an AI searching raw notes every time you ask (classic RAG, where nothing builds up), an LLM reads each source once and folds it into a persistent wiki of linked pages, updating what's already there.
- **Three layers.** Raw sources the LLM reads but never changes, a wiki the LLM owns and you read, plus a schema file of rules that turns a general chatbot into a disciplined wiki maintainer. You and the LLM refine the rules together.
- **Three jobs.** *Ingest* a source, *query* the wiki (and file good answers back into it) and *lint* it for contradictions, stale claims and orphan pages. An index and an append-only log keep it navigable.
- **The insight that sold me.** People abandon wikis because the upkeep outgrows the value. For an LLM, the upkeep is close to free. His framing: Obsidian is the IDE, the LLM is the programmer and the wiki is the codebase.

My part was fitting the pattern to my homelab and my life: where it runs, which agent maintains it, how it syncs, how my thoughts become notes to ingest and how much I let it do on its own.

## What we built

<div class="cards" markdown="1">

### A wiki the agent owns
Pages for people, projects (things with an end), areas (things that never end, like money, home and career), topics and saved answers. Plus a one-page overview and an "open loops" list of action items pulled from my sources that I tick off in Obsidian.

### Sources it can't touch
The agent's rules say never to edit a source, and the setup makes sure of it: the sources folder is mounted read-only into its container. It can read everything I save and change none of it.

### Supervised by design
`kb ingest` shows me the takeaways and every page the agent plans to create or update, then waits for my OK. Each session is one Git commit, so a bad run is one `kb undo` away.

### On every device, no cloud
Syncthing keeps the vault identical on the server, my phone and my desktop, device to device over Tailscale. The Obsidian Web Clipper saves articles straight into the sources folder.

</div>

## How it works

The vault lives on the homelab's ZFS mirror with hourly snapshots. The maintainer is Google's Gemini CLI, running in a Docker container that can see nothing but the vault. It uses a paid-tier API key so my notes aren't used for training, and it only sees a source when I run an ingest on it. Word documents get converted to Markdown on the way in, since the agent only reads text, images and PDFs.

The rules live in an `AGENTS.md` file at the top of the vault: page types, naming, how to cite sources, what never to copy (passwords, account numbers) and the exact steps for ingest, query and lint. When a convention annoys me, I open a session and we change the rules together. That file is where most of the tuning happens.

I'd love this to be fully local, but keeping a dozen linked pages consistent for every source is beyond the small models an 8 GB GPU can run today. The local model still gets a job: reading the finished wiki is much easier than maintaining it.

One of my future goals with beefing up the basement compute stack will be to take the Gemini API out of the loop entirely, its place taken by a more powerful local model 

## What's next

- **Shared context for all of my agents:** Gemini, Hermes & Claude will all greatly benefit from one centralized repository of context to pull from rather than disparate local sources. As the wiki builds over time, I should see much more consistency in each agent's execution over their domains & assigned jobs.
- **Ask it from my phone:** give the local AI read-only tools over the wiki, the same way it already answers questions about my finances.
- **Automatic ingest:** once supervised runs feel right, new sources get picked up on a timer, with a summary of every change in Discord.
- **Thinking out loud in the car:** an Android Auto app records 5 to 15 minutes of talking, and the transcript becomes one more source.

## Lessons learned

1. **Test the idea before committing big dollars.** I don't love the idea of using a cloud API based agent as my wiki's librarian, but I knew the local AI hardware that I have in place today isn't able to do the job. I opted to test the concept using a cheaper path over a buy-to-build strategy. Now, if the wiki works and provides me value over time, I can easier justify the upgrade to more powerful local AI hardware
2. **Put the rules in the setup, not just the prompt.** "Never edit a source" is an instruction. A read-only mount is a guarantee. Same lesson as my data platform, different tool.
3. **Supervise before you automate.** Reviewing the agent's plan on the first ingests is where the conventions got tuned. Automation comes after it earns trust.
4. **Make undo cheap, then let it work.** One commit per session meant I could let the agent write freely across many pages and still back out a bad run in one command.
5. **Formats are a real constraint.** My first sources were Word documents, which the agent can't read. A conversion step fixed it without ever touching the originals.
6. **Read every option in the sync setup.** A folder accidentally created as "Receive Encrypted" quietly rejected every file, and that type can't be changed afterwards. Removing it and adding it back fixed it; the files stay put.
