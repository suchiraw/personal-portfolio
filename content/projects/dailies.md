---
title: Dailies
order: 1
featured: true
kicker: Android app
status: Live
summary: A habit tracker and checklist app for Android, with actionable reminders, custom trackers and a 15-week insights heatmap.
intro: "A personal habit tracker and checklist app: reminders you can act on from the notification, trackers for anything you log, and insights that tell you how it's actually going."
tags: [React Native, Expo, Material 3]
leaf: c
links:
  - label: Try the live demo ↗
    url: https://dailychecklist.expo.app
  - label: Showcase repo
    url: https://github.com/suchiraw/dailies-demo
facts:
  - label: Role
    value: Solo — design & build
  - label: Platform
    value: Android · web demo
  - label: Stack
    value: React Native · Expo
  - label: Timeline
    value: "[e.g. 3 months, 2026]"
gallery:
  - caption: Today
    image: ""
  - caption: Schedule
    image: ""
  - caption: Log
    image: ""
  - caption: Insights
    image: ""
skills:
  - React Native
  - Expo
  - Local notifications
  - Material 3 theming
  - Data visualization
  - Offline-first storage
---

## The problem

[Why you built it — what habit and reminder apps got wrong for you, and what you wanted instead. Two or three sentences in your own words.]

## What I built

<div class="cards" markdown="1">

### Reminders with actions
Done, Snooze or Ignore right from the notification. Repeat on chosen weekdays or every X days.

### One-time reminders
Calls, errands and appointments, kept out of habit stats.

### Custom trackers
Log weight, water or anything else, with units and a daily latest, average or total. Can link to reminders.

### Insights
Completion rates, streaks, a 15-week heatmap, weekday results and plain-language observations.

</div>

## How it works

Built with React Native and Expo. Notifications run through `expo-notifications` with action buttons, and all data stays on the device. The theme is generated from a single seed color with Google's material-color-utilities, in light, dark or system mode.

[Key decisions and trade-offs — e.g. why local-only storage, how streaks are calculated, how the web demo is seeded with 60 days of sample data.]

## Lessons learned

1. [What surprised you or broke — e.g. Android notification quirks]
2. [What you'd do differently next time]
3. [What's next for the app]
