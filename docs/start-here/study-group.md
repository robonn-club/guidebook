# Study group: the path in six weeks

> Six weeks, one lesson a week. Everyone reads and runs the lesson alone, and you meet
> for 90 minutes to compare, argue and break things together.

---

## How a week works

**Before you meet**, everyone reads the lesson, does the calculation by hand and runs the program. That takes
between 45 and 90 minutes. The [browser version](index.md#the-path) works on any laptop, so nobody needs to
install anything for the first week.

**The meeting** has the same four parts every week:

| Time | What you do |
|---|---|
| 15 min | One person explains the lesson's main idea at a whiteboard, without slides |
| 15 min | Compare the hand calculations and the answers to "Check yourself" |
| 45 min | Work in pairs on the checked exercise, then on the week's experiment |
| 15 min | Each pair shows one thing that surprised them, and you pick next week's explainer |

**Change the explainer every week.** Explaining an idea shows you quickly which part of it you have not understood yet.

## The six weeks

| Week | Lesson | Experiment for the meeting | You are done when |
|---|---|---|---|
| 1 | [The Bayes filter](1-bayes-filter.md) | Kidnap the robot (Exercise 3). Who finds the settings that recover fastest? | check 1 passes, and everyone can say what a belief is |
| 2 | [The Kalman filter](2-kalman-filter.md) | Give the filter a wrong GPS noise (Exercise 2) and guess the plot before you run it | check 2 passes, and everyone can explain the Kalman gain |
| 3 | [The EKF](3-ekf-localization.md) | Build an overconfident filter (Exercise 2). Which number gives it away? | check 3 passes, and everyone has tested a Jacobian numerically |
| 4 | [The particle filter](4-particle-filter.md) | Make the world symmetric (Exercise 2) and bet on which cluster survives | check 4 passes, and everyone can say when an EKF is not enough |
| 5 | [Occupancy grids](5-occupancy-grid.md) | Draw your meeting room as `ROOM` (Exercise 4) and map it | check 5 passes, and everyone can explain why the map needs the pose |
| 6 | [Planning and control](6-plan-and-follow.md) | Plan and drive through the room from week 5. Which pair drives it fastest without a collision? | check 6 passes, and a robot crosses your own room |

Week 3 has the longest lesson. Split it over two meetings if the matrices are new to the group.

## Tips for the person who organizes it

- **Keep the group small.** With more than eight people, split the exercise time into two rooms.
- **Fix the day and the room** for all six weeks before you start.
- **Collect open questions** in one shared place. Take the ones nobody can answer to someone who knows, or
  [open an issue](https://github.com/robonn-club/guidebook/issues).
- **Tell us what was unclear.** A sentence that confused your whole group should be rewritten, and
  [you can do it](../CONTRIBUTING.md).

## After week six

Your group can now build something that drives. Choose a track in
[Prototype Space](https://robonn-club.github.io/prototype-space/tracks/), such as the
[mobile robot](https://robonn-club.github.io/prototype-space/tracks/mobile/), and plan the first build together.
