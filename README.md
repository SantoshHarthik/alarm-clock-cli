# Python CLI Alarm Clock

A small command-line alarm clock written in Python. The user provides a time, the app schedules the next occurrence of that time, waits, and prints an alarm message.

## Overview

This project is intentionally simple: it supports one foreground alarm at a time. It is meant to demonstrate input validation, date/time handling, basic CLI flow, and graceful cancellation.

## Scope

I kept the scope limited to one foreground alarm so the project could stay focused on the core behavior: parsing input, validating time, scheduling the next alarm, waiting, and handling cancellation cleanly.

Features like multiple alarms, persistence, snooze, and notifications are useful, but they would add more state management and edge cases than this MVP needs. For this assignment, I prioritized a small working program with clear tradeoffs over a larger feature set.

## Assumptions

- Alarm times use the local system clock.
- Input is provided as `H:MM` or `HH:MM`, such as `7:30` or `07:30`.
- If the requested time has already passed today, the alarm is scheduled for tomorrow.
- The app runs in the foreground until the alarm triggers or the user cancels it.
- No alarm is saved if the program exits.
- Terminal output is enough for the alarm notification.

## Design Decisions

- `alarm.py` handles CLI concerns: arguments, user-facing messages, errors, and cancellation.
- `scheduler.py` handles time parsing, validation, scheduling, and waiting.
- A custom `InvalidAlarmTimeError` keeps expected input errors separate from other failures.
- The scheduling function accepts an optional `now` value so the date logic can be tested without waiting in real time.
- No external dependencies are used.

## Project Structure

```text
.
├── alarm.py
├── scheduler.py
└── README.md
```

## How To Run

From the project directory:

```bash
python3 alarm.py 7:30
```

## Example Usage

```bash
python3 alarm.py 07:30
```

Example output:

```text
Alarm set for 2026-06-10 07:30.
Press Ctrl+C to cancel.
Alarm! Time is up.
```

To cancel while waiting:

```text
Alarm cancelled.
```

## Edge Cases Handled

- Missing or extra command-line arguments
- Invalid formats like `0730`, `7:3`, `07-30`, or `07:30:00`
- Non-numeric input
- Out-of-range times like `24:00` or `12:60`
- Times that already passed today
- `Ctrl+C` while the alarm is waiting

## Testing Approach

I tested this manually with:

- Valid inputs such as `7:30` and `07:30`
- Invalid inputs such as `24:00` and `7:3`
- A time earlier than the current time to confirm it schedules for tomorrow
- A near-future alarm to confirm the wait and trigger behavior
- `Ctrl+C` during the wait

The scheduling logic is written so it could be unit tested by passing a fixed `now` value into `get_next_alarm_datetime`.

## Tradeoffs And Deferred Features

I kept the MVP focused on a single foreground alarm. The following features are intentionally deferred:

- Multiple alarms
- Snooze
- Recurring alarms
- Sound playback
- Desktop notifications
- JSON persistence
- Background or daemon mode
- Editing, listing, or deleting alarms
- Timezone support
- Natural language input

JSON persistence was considered, but it did not add enough value for this version. Since the app blocks in the foreground, saving alarm state would introduce extra cases without changing the core behavior much.

## AI Usage

I used AI during the planning phase to clarify the MVP scope, compare optional features, and identify assumptions in the vague parts of the prompt. During implementation, I used AI to review the separation between CLI code and scheduling logic, check for edge cases, and look for unnecessary complexity.

The final scope and implementation were kept intentionally small so the project stayed practical for a take-home assignment.
