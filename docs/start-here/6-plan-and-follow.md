# 6 · How do I get there? Plan a path and follow it

> The robot knows where it is and what the rooms look like. Now it has to go somewhere. By the
> end of this lesson it will plan the shortest way across your Lesson 5 map and drive it
> without touching a wall.

!!! info "Lesson 6 of 6 · about 75 minutes"
    **You need:** [Lesson 5](5-occupancy-grid.md), and the robot's motion model from
    [Lesson 3](3-ekf-localization.md#the-motion-model-and-its-jacobians).<br>
    **You will be able to:** find a shortest path with A\*, keep a safe distance from walls, and
    steer a robot along a path with pure pursuit.

---

## The problem

The robot stands in the bottom left corner of the first room and should go to the top right corner of the
second. This splits into two jobs:

- **Planning** happens once, before driving: which way through the rooms is shortest?
- **Control** happens ten times a second: how fast should I drive and turn right now, so that I stay on
  that way?

Why not only plan? Because the wheels slip and the pose estimate is a little off. A robot that replays
a fixed list of commands drifts away from the path, as dead reckoning did in Lesson 3.

## Make the robot a point

The robot is a disc with a radius of 20 cm, and a path of cells has no width. The fix is to grow every obstacle by the
robot's radius. After this **inflation**, the planner may treat the robot as a point.

```python title="examples/plan_and_follow.py"
--8<-- "plan_and_follow.py:inflate"
```

Unknown cells count as blocked too: the robot should not plan through a place it has never seen.

## Plan: A\* looks toward the goal first

From each cell the robot can step to eight neighbours. A straight step costs 1 and a diagonal step costs
$\sqrt{2} \approx 1.41$. We want the cheapest chain of steps from start to goal.

A\* ("A star") explores cells in order of the smallest

$$
f(\text{cell}) = g(\text{cell}) + h(\text{cell})
$$

- $g$ is the cost of the best known way **from the start** to this cell.
- $h$ is the **heuristic**, a guess of the cost that remains **to the goal**. We use the straight-line distance.

If the guess is never too high, the first path that A\* finds to the goal is a shortest one. Such a heuristic is called
**admissible**. The straight line qualifies, because no path is shorter than it.

```python
--8<-- "plan_and_follow.py:astar"
```

Without a heuristic ($h = 0$), this is **Dijkstra's algorithm**. It finds a path of the same length, but it
searches in all directions:

![Cells expanded by Dijkstra (423) and by A* (200) on the same map](assets/astar_search-light.svg#only-light)
![Cells expanded by Dijkstra (423) and by A* (200) on the same map](assets/astar_search-dark.svg#only-dark)

## Follow: chase a point on the path

**Pure pursuit** works as you do when you follow a line on the floor: look at a point a little ahead and steer
toward it. That distance is the **look-ahead** $L$.

Let $\alpha$ be the direction to the point, seen from the robot. Exactly one circle leaves the robot in its driving
direction and passes through the point. To drive along it, turn at

$$
\omega = \frac{2\,v \sin \alpha}{L}
$$

```python
--8<-- "plan_and_follow.py:pursuit"
```

??? note "Where does the formula come from?"
    The robot moves on a circle of radius $R$, and the straight line to the point is a chord of length $L$. The
    angle between that chord and the driving direction is $\alpha$, so $L = 2R \sin\alpha$. Driving a circle of radius
    $R$ at speed $v$ needs $\omega = v / R$. Put the two together.

## Work it out by hand

**Part 1: A\*.** The robot is at S and wants to go to G. Cells marked `#` are blocked, and diagonal steps past the
corner of a blocked cell are not allowed.

| | x = 0 | x = 1 | x = 2 | x = 3 |
|---|---|---|---|---|
| **y = 2** | . | . | . | . |
| **y = 1** | S | # | # | G |
| **y = 0** | . | . | . | . |

What are $h(S)$ and the length of the shortest path?

??? success "Answer"
    $h(S) = 3$, the straight line through the blocked cells. The shortest path goes up, three cells to the right and down,
    so it costs $1 + 3 + 1 = 5$. The guess was too low, which is allowed. The way through the bottom row is
    equally short.

**Part 2: pure pursuit.** The target is 1 m ahead of the robot and 0.5 m to its left. The robot drives at
0.5 m/s. How fast should it turn?

??? success "Answer"
    $L = \sqrt{1^2 + 0.5^2} = 1.118$ m and $\sin\alpha = 0.5 / 1.118 = 0.447$. So
    $\omega = 2 \cdot 0.5 \cdot 0.447 / 1.118 = 0.40$ rad/s, to the left.

## Run it

```bash
python examples/plan_and_follow.py
```

[Run in browser](https://robonn-club.github.io/guidebook/lab/notebooks/index.html?path=6-plan-and-follow.ipynb){ .md-button }

The program maps the rooms as in Lesson 5, then plans and drives. In its picture, `-` marks inflated cells
and `o` marks the path:

```text
Plan: 9.45 m long, found after expanding 200 cells
########################################
#------------------#-------------------#
#-................-#-.......ooooooooG.-#
#-..------........-#-......o.------...-#
#-..-####-........-#-.....o..-####-...-#
#-..-####-........-#-....o...-####-...-#
#-..-####-........-#-...o....-####-...-#
#-..------........---..o.....------...-#
#-....................o...............-#
#-..................oo................-#
#-...............ooo..................-#
#-..............o.---.................-#
#-.........ooooo..-#-.................-#
#-........o.-----.-#-...----..........-#
#-.......o..-###-.-#-...-##-..........-#
#-.....oo...-###-.-#-...-##-..........-#
#-..Soo.....-###-.-#-...-##-..........-#
#-..........-----.-#-...----..........-#
#------------------#-------------------#
########################################

Drive: 182 steps, 8.96 m
  distance to the goal at the end:   0.11 m
  mean distance to the planned path: 0.04 m
  closest distance to an obstacle:   0.33 m (robot radius 0.2 m)
```

The drive is shorter than the plan. The planned path has corners of 45°, and the controller rounds them.

## Tune it: three experiments

This command repeats the drive 50 times for each setting:

```bash
python examples/plan_and_follow.py --compare
```

**The heuristic trades speed for length.** Three times the straight line is no longer admissible. A\* then expands
less than a quarter of the cells, and its path is 4 % longer. Real planners sometimes accept that trade.

```text
Heuristic              cells expanded   path length
  none (Dijkstra)           423             9.45 m
  straight line             200             9.45 m
  3 x straight line          46             9.86 m
```

**The look-ahead must be neither too short nor too long.** At 0.1 m, the robot reacts to every small error of its pose
estimate and starts to circle. At 2 m, it cuts corners and hits a crate on every run.

```text
Look-ahead   distance to path   collisions (out of 50 runs)
  0.1 m          0.085 m             23
  0.5 m          0.035 m              0
  1.0 m          0.062 m              0
  2.0 m          0.104 m             50
```

![The same path driven with a look-ahead of 0.1 m, 0.5 m and 2 m](assets/pursuit_lookahead-light.svg#only-light)
![The same path driven with a look-ahead of 0.1 m, 0.5 m and 2 m](assets/pursuit_lookahead-dark.svg#only-dark)

**Inflation is not optional.** Without it, the plan is just as long and touches the corners. The robot collides on every run.

```text
Inflation   path length   collisions (out of 50 runs)
  0.0 m         9.45 m          50
  0.2 m         9.45 m           0
```

## Common mistakes

| Mistake | What you will see |
|---|---|
| Planning for a point, driving a disc | The path hugs the walls and the robot scrapes along them |
| A heuristic that guesses too high | A path that looks fine but is not the shortest |
| Comparing metres with cells in $g$ and $h$ | A\* behaves like Dijkstra, or stops finding shortest paths |
| Forgetting `wrap_angle` for $\alpha$ | $\sin\alpha$ hides it here, but any controller that uses $\alpha$ itself turns the long way round |
| Looking for the nearest point on the whole path when the path crosses itself | The robot jumps to a later part and skips a section |

## Check yourself

??? question "1. Does A* still find a shortest path with h = 0?"
    Yes. Zero is never too high, so it is admissible. A\* then becomes Dijkstra's algorithm: correct, but slower,
    because nothing pulls the search toward the goal.

??? question "2. The target lies behind the robot, so α is close to 180°. What does pure pursuit do?"
    $\sin\alpha$ is close to 0, so the robot drives almost straight on, away from the target. Real controllers check for this and
    turn on the spot first.

??? question "3. Someone puts a box on the path while the robot drives. What is missing?"
    The robot never looks again. It should keep mapping while it drives, inflate the new obstacle, and
    plan again when the path is blocked. Navigation software such as Nav2 does this again and again while the robot drives.

## Exercises

1. **A better heuristic:** the robot moves in steps of 45°, so the straight line guesses too low. Compute the exact cost on an
   empty grid. How many cells does A\* save?
2. **A narrower door:** make the gap in `ROOM` three cells wide, then two. When does the planner stop
   finding a path, and why so early?
3. **Drive faster:** pass `v=3.0` to `drive`. A look-ahead of 0.3 m works at 0.5 m/s. Does it still work now? Find the
   shortest look-ahead that works at several speeds, and a rule that connects the two.
4. **Join the lessons:** in `drive`, replace the noisy `estimate` with the EKF from Lesson 3. Put a few poles in the
   rooms as landmarks.

### Check your answer to Exercise 1

Write the heuristic in `examples/exercises/lesson_6.py`:

```python title="examples/exercises/lesson_6.py"
--8<-- "exercises/lesson_6.py:stub"
```

```bash
python examples/exercises/check.py 6
```

??? success "Expected result and solution"

    ```text
    Correct! A* expands 152 cells with your heuristic instead of 200, and the path is just as short.
    ```

    ```python
    --8<-- "exercises/solutions.py:lesson_6"
    ```

## Go deeper

- **Interactive:** Amit Patel's [Introduction to A\*](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
  lets you move walls and watch the search spread.
- **Video:** [Robot Motion Planning using A\*](https://www.youtube.com/watch?v=HR1TNa8Lp7w), Cyrill Stachniss
  (Universität Bonn).
- **Free book:** Steven LaValle, [*Planning Algorithms*](http://lavalle.pl/planning/), Chapter 2 *Discrete Planning* covers
  Dijkstra and A\*.
- **The A\* paper:** P. Hart, N. Nilsson and B. Raphael, "A Formal Basis for the Heuristic Determination of Minimum Cost
  Paths," *IEEE Transactions on Systems Science and Cybernetics* 4(2), 1968,
  [doi:10.1109/TSSC.1968.300136](https://doi.org/10.1109/TSSC.1968.300136).
- **Pure pursuit in practice:** R. C. Coulter,
  [Implementation of the Pure Pursuit Path Tracking Algorithm](https://www.ri.cmu.edu/pub_files/pub3/coulter_r_craig_1992_1/coulter_r_craig_1992_1.pdf),
  Carnegie Mellon University, 1992. It explains how to choose the look-ahead.
- **More resources:** the [Control & Planning](../courses/11_control_and_planning/README.md) course page.

---

## You finished the path

Your robot can now answer all three questions: where am I, what is around me, and how do I get there? You also know how to
test each answer.

To learn more, see [after the path](index.md#after-the-path). To build a real robot, start with the
[mobile robot track](https://robonn-club.github.io/prototype-space/tracks/mobile/) in Prototype Space.
