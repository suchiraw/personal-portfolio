---
title: Don't fear the terminal
date: 2026-12-27
summary: >-
  I spent my whole career politely avoiding the black window with the blinking
  cursor. Then I built a homelab, and one small command changed my mind.
thumbnail: img/Gemini_Generated_Image_7101b602dff90364.jpeg
project: homelab
draft: false
---
*A confession from someone who now runs two servers and a 30U rack in his basement: until about a month ago, the terminal scared me.*

"Growing up" in my career meant wearing a lot of similar looking hats: UX analyst, then business analyst, then analytics engineer, now product management -- SQL was always my comfort zone. Give me a database & a graphical editor to poke at it with, and I was a happy guy. Anything past that felt like somebody else's territory. Linux looked like a lot to learn. PowerShell straight up spooked me. No buttons, no menus, just a cursor blinking at me like I was supposed to know what to say.

## If Claude doesn't get to type, someone else has to

When I started building [my homelab](/projects/homelab/) with Claude, I set a firm rule: the agent never gets direct access to the server. It can propose changes & explain them, but it can't log in. Working in financial services beat human-in-the-loop-always thinking into my head, and this area in my personal life felt like it could benefit from that particular ideology too.

What I hadn't thought through is that *somebody* still had to log in and type the commands. Surely there was someone more qualified, right?

There was not. So I became the hands. Claude would write out a command and explain what each piece did, then I'd read it, paste it in and send back whatever came out. For a while this was glorified copy & paste. But read enough explanations of enough commands and, annoyingly, you start to learn things.

## pct enter 100

There's one command I asked for over and over again. Most of my apps run in Docker, and to do anything with them I first have to get inside the container where Docker lives. So every time: "hey, what's the Docker enter command again?" And every time, the same patient answer:

```bash
pct enter 100
```

Then one day I just typed it. No asking, no scrolling back through the chat to find it. My fingers knew where to go.

It's three words. It is objectively not impressive. **I was thrilled.**

The best part is that it isn't even a Docker command, which I can now explain to you. `pct` is Proxmox's tool for managing its containers, `100` is the ID number of mine and `enter` does exactly what it says. Docker just happens to live in there. A month ago I didn't know enough to be wrong about that.

## I'd been doing this the whole time

Here's what I wish someone had told me ten years ago: if you write SQL, you already type precise little instructions at a machine and read what it sends back. The terminal is the same habit with a different syntax.

- `docker ps` is `SELECT * FROM containers WHERE status = 'running'`
- `grep error` is `WHERE line LIKE '%error%'`
- `head` is `LIMIT 10`
- Piping one command into the next is stacking CTEs
- `rm` is a `DELETE` with no transaction to roll back, so yes, a healthy amount of fear can stay

Once that clicked, Linux stopped looking like a wall and started looking like a book I was starting to get the hang of reading, with a pretty decent tutor by my side (claude) -- the whole thing felt much less like a daunting cliff to climb.

## It broke on Christmas

On Christmas Day, the power went out. The server came back up by itself like a champ. Seventeen of the apps on it did not.

The old me would have gone looking for a button to press, or sent a blind power cycle + a prayer. This time I opened a terminal, and Claude and I worked through it. The answer was kind of delightful: the server boots faster than my router does. Docker was starting up before the server's container had been handed a network address, finding nothing there and giving up. One command brought everything back, and one more taught Docker to wait its turn.

No graphical editor was ever going to tell me that story. That's the part I didn't expect to **enjoy**. The terminal is where you get to ask the machine what happened, and it answers you with pages of logs (as long as you don't typo your question).

## If it spooks you too

1. **Ask "why" about every command.** Never paste and execute a command you can't explain back in a sentence. An AI agent will never get tired of you asking, and I have tested this extensively. If you're like me and you learn by doing, this is a great way to build the mental muscle memory.
2. **Learn which commands only look.** A lot of them just show you things and change nothing. Wander around with those first.
3. **Practice on something you're allowed to break.** An old PC from the basement is perfect. The laptop with your medical records is not.
4. **Let repetition do the work.** I never sat down to memorize anything. I just needed the same door opened enough times that I learned where the handle was.

I'm not a sysadmin. I still ask Claude for plenty, and anything that deletes data gets read twice. But I've gone from avoiding the terminal to looking forward to opening it, and that's a sentence I never expected to write.