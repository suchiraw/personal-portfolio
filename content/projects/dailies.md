---
title: Dailies
order: 1
featured: false
draft: false
date: 2026-11-27
kicker: Android app
status: Live
status_note: Live
summary: >-
  My one-stop shop for habit tracking, checklists & a personal leaderboard that
  gamifies healthy self-improvement in a fun way.
intro: >-
  My one-stop shop for habit tracking, checklists & a personal leaderboard that
  gamifies healthy self-improvement in a fun way.
tags:
  - React Native
  - Expo
  - Material 3
links:
  - label: Try the live demo ↗
    url: https://dailychecklist.expo.app
  - label: Showcase repo
    url: https://github.com/suchiraw/dailies-demo
facts:
  - label: Project Type
    value: Personal Android App
  - label: Platform
    value: Android | Web Demo
  - label: Stack
    value: React Native | Expo
  - label: Timeline
    value: 2 Days
gallery:
  - caption: Today
    image: img/dailies/today.png
  - caption: Schedule
    image: img/dailies/schedule.png
  - caption: Log
    image: img/dailies/log.png
  - caption: Insights
    image: img/dailies/insights.png
skills:
  - React Native
  - Expo
  - Local notifications
  - Material 3 theming
  - Data visualization
  - Offline-first storage
leaf: c
leaf_flip: false
---
## The problem

Life has become so **busy** for me in the past little while: more scope at work, a bigger house & a beautiful family -- all positive, healthy signs of "growing up". 

That being said, managing every new angle brings its own fun challenges. I have slowly found myself falling into older, bad habits while consistency in adopting new, good habits is becoming harder and harder to juggle amidst a growing list of mental to-dos.
## Framing the solution

With a couple of days off around the holidays with not much going on, I sat down and thought about a systemized solution to the issue: ***How might I** use my existing routines & habits as a way to build a feedback-enforced system to help me adopt new habits (and shame me when I don't)?*

This started with running some "discovery" -- evaluating my own routines:
- What's the first thing I do when I wake up? Check my phone.
- Where do I go to figure out what my next to-do is? My phone, personal calendar or work calendar.
- What never leaves my side, ever? My phone.
- Where do the data, logs and feedback on actions taken show up for the stuff I'm trying to track? If I'm lucky, a specific app like Garmin, else nowhere.

From there, I knew that solving for the JTBD (Job to be Done, for you non-product folks) absolutely had to do 3 things:
- Use my phone as the surface for inputs and outputs
- Consolidate scheduling, tracking & notifying in one place
- Make feedback easy to find, and easy to action

Surely a day with Claude could wrap this up into a neat little Android app, right?

## What we built

The way of working: Claude writes the PRs and I approve, test & give feedback for the next build.

<div class="cards" markdown="1">

### Reminders with actions
The core of the app: Done, Snooze or Ignore right from the notification. Repeat on chosen weekdays or every X days. Scheduled and managed within the app itself.
### One-time reminders
Calls, errands and appointments, kept out of habit stats. It also breaks the lazy habit of throwing everything onto my work calendar.
### Custom trackers
Log weight, water or anything else, with units and a daily latest, average or total. Linked to reminders which ask to log an entry on a recurring basis. Exports to Excel.
### Insights
Completion rates, streaks, a 15-week heatmap, weekday results and plain-language observations. Turns the daily tasks into an evergreen mini-game where I can challenge myself to do better by my numbers every day/week/month.

</div>

## How it works

Built with React Native and Expo. Notifications run through `expo-notifications` with action buttons, and all data stays on the device. The theme is generated from a single seed color with Google's material-color-utilities, in light, dark or system mode.
### Data is only stored locally

It's a personal app, and not something that I currently intend to sell/monetize. Adding back-end infrastructure to persist sessions, store data off device, create accounts, etc. would be cool but isn't necessary for executing on the use case I'm solving for. There is a known risk of data loss if my phone were to suddenly die/break/get lost, which I accept. In the case where I'm knowingly swapping devices, the export to Excel and import data features cover me nicely.

## Lessons learned

1. Android is **king** in the world of personal apps. This type of project is extremely painful, if not impossible, in Apple's ecosystem due to harsher rules and constraints on building apps:
	1. Mac hardware is needed just to compile an iOS native app, else you'll need to pay for a specialized compiler cloud service.
	2. Unless you'd like to pay $99/year, Apple restricts free-tier sideloaded apps to a max of 3 with certificates that must be refreshed manually every 7 days.
	3. If you have a use case similar to this project, but run iOS as your daily driver -- consider a web app hosted on a private server instead. Far less of a headache.
2. Claude is unable to test certain features (Android notifications) locally. A quick build -> test -> refine loop on a real device is a huge benefit.
3. Adding a feature to generate fake/test data as inputs to features reliant on data aggregation (insights/logging modules) is extremely helpful for end-to-end testing.

