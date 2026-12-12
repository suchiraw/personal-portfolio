---
title: Personal Data Platform
order: 5
featured: false
draft: true
kicker: Data
status: In progress
status_note: In progress | part of the Homelab
notes:
  - Config repo is private
summary: >-
  A small, private data stack for household finances: tables defined as code,
  a spreadsheet uploader that masks and dedupes, and a local AI model that
  answers questions about the data without it ever leaving the house.
intro: >-
  Bank and card exports are messy, overlapping and sensitive, so they mostly sat
  in a downloads folder. I wanted them in one place I own, queryable with real
  SQL, and askable in plain English, without handing my finances to a cloud
  service. It runs on the homelab, and every schema change ships through a pull
  request.
tags:
  - Postgres
  - Streamlit
  - Ollama
facts:
  - label: Project Type
    value: Data platform
  - label: Runs on
    value: Homelab (Proxmox LXC + Docker)
  - label: Stack
    value: Postgres | Atlas | Streamlit | MCP + Ollama
  - label: Timeline
    value: 2 days
skills:
  - PostgreSQL
  - Schema as code (Atlas)
  - Python (pandas, psycopg)
  - Streamlit
  - Data masking
  - Deduplication design
  - MCP tool servers
  - Local LLMs (Ollama, Open WebUI)
  - GitOps
leaf: d
leaf_flip: false
---
## The problem

Every bank and card hands you a CSV or a spreadsheet, each shaped a little differently, and each download overlaps the last one. None of them have a transaction ID, so loading two exports means loading the same coffee twice. And because it's financial data, the usual answer of "throw it in a cloud tool" was off the table.

*"Years of spending data sitting in a downloads folder. **How might I** turn it into something I can query and ask questions of, while it never leaves the house?"*

## What we built

<div class="cards" markdown="1">

### Tables as code
Every table is a plain `CREATE TABLE` file in the repo. A schema tool compares the files to the live database and applies the difference on merge. Deleting a line can't delete data: drops are blocked unless I explicitly allow them.

### A spreadsheet uploader
Drop in an Excel or CSV file, pick a table, and it matches the headers, checks every value against the column types and lists problem cells by spreadsheet row. Each file loads in one go or not at all.

### Masking before anything lands
Card numbers, account numbers and email addresses in text columns are redacted to `****1234` / `[email]` before a row ever reaches the database.

### Duplicate rules per table
Each table declares what counts as a duplicate, right in its SQL. Overlapping exports get skipped automatically, and the uploader says how many rows it skipped before you load.

### Ask it questions, locally
A small read-only tool server lets a local model on the GTX 1070 look up tables, columns and real category values, then run queries. It shows the SQL it ran under every answer.

</div>

## How it works

Postgres runs as one more Docker stack, with a read-only user for anything that only needs to look. The uploader and the AI tool server are small Python services built straight from the repo, so changing either is a pull request like the rest of the homelab. I query day to day from DBeaver on my laptop, over Tailscale.

The tricky part was duplicates without IDs. The uploader builds a key from the columns that identify a row: dates written one way, amounts to the cent, descriptions with case and spacing ignored. Then it adds an occurrence number, so two identical coffees on the same day both load, while the same two coffees in next month's overlapping export get skipped. Tables that do have an ID (invoice numbers, order numbers) can just use it as-is.

The AI side is deliberately boring about safety. The model connects as a user that can only read, every query runs in a read-only transaction with a time limit and a row cap, and a token keeps other devices on the network out. A wrong query can give a wrong answer, but it can't change a thing.

## Lessons learned

1. **Dedupe is a product decision, not a technical one.** "Are two identical rows the same thing?" has different answers for transactions and for a contact list. Making that a per-table setting beat any clever one-size-fits-all rule.
2. **Cut the tools that don't earn their place.** I set up a BI dashboard tool and ripped it out a day later. For someone who writes SQL, a good desktop client was faster than a web UI that couldn't keep up with new tables.
3. **Keep the schema plain.** Every abstraction I added on top of SQL had to be explained. A `CREATE TABLE` file explains itself.
4. **Put safety in the database, not the prompt.** Telling a model "only read" is a suggestion. A read-only user in a read-only transaction is a guarantee.
5. **Measure before blaming the hardware.** The local model felt painfully slow until one timing run showed it "thinking" through ~4,800 tokens to write a 50 word answer. Turning thinking off took answers from minutes to seconds on the same GPU.
