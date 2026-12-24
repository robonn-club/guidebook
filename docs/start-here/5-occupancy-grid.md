# 5 · What's around me? Occupancy grid maps

> A robot knows where it is, but not what the rooms look like. By the end of this lesson you
> will have drawn a map from 72 laser scans. The filter inside every cell is the one from
> Lesson 1.

!!! info "Lesson 5 of 6 · about 60 minutes"
    **You need:** [Lesson 1](1-bayes-filter.md) and sine and cosine. Lessons 2 to 4 help, but you can skip them.<br>
    **You will be able to:** turn laser scans into a map, explain why robots store log-odds
    instead of probabilities, and say what a wrong pose does to a map.

---

## The problem

Lessons 1 to 4 asked "Where am I?" and gave the robot a map. This lesson turns the question
around: the robot knows its pose and has to draw the map itself.

The robot drives through two rooms that are 10 m by 5 m together. Its **lidar** sends out 120 laser beams
in a circle and measures how far each one travels before it hits something. A beam reaches
4 m at most, and its error is about 3 cm.

Each beam tells the robot two things:

- **Where it ended**, there is probably an obstacle.
- **Where it passed through**, there is probably nothing.

A beam says nothing about what lies behind the obstacle.

## The idea: one small Bayes filter per cell

Divide the floor into square cells of 25 cm. Each cell is in one of two states, *occupied* or
*free*, and the robot keeps one number for it: $p(\text{occupied})$. It starts at 0.5, which means
"I know nothing."

This grid of probabilities is an **occupancy grid map**. The rooms stand still, so there is
no predict step. Only the correct step of Lesson 1 remains, once for each beam that touches the cell.

!!! note "The shortcut: cells do not talk to each other"
    The filter treats every cell on its own. That is not quite true, because a wall cell
    usually has wall cells beside it. The shortcut makes mapping fast: 800 small
    problems replace one with $2^{800}$ possible maps.

### Log-odds turn multiplying into adding

Lesson 1 multiplied by a likelihood and then normalized. For a cell with only two states,
there is a shorter way. Store the **log-odds** instead of the probability:

$$
l = \log \frac{p}{1 - p}
\qquad\qquad
p = \frac{1}{1 + e^{-l}}
$$

| $p(\text{occupied})$ | 0.1 | 0.4 | 0.5 | 0.7 | 0.9 |
|---|---|---|---|---|---|
| log-odds $l$ | −2.20 | −0.41 | 0 | 0.85 | 2.20 |

Zero means "unknown", positive means "probably occupied" and negative means "probably free".
Correcting a cell is now one addition:

$$
l \leftarrow l + \begin{cases}
\log \frac{0.7}{0.3} = 0.85 & \text{the beam ended here}\\[2pt]
\log \frac{0.4}{0.6} = -0.41 & \text{the beam passed through}
\end{cases}
$$

The two numbers are the **inverse sensor model**: they say how much one beam should change
the robot's mind. A hit counts for more than a pass, because a beam often grazes a cell that
is partly full.

??? note "Why does adding log-odds equal Bayes' rule?"
    Write Bayes' rule once for *occupied* and once for *free*, and divide the two. The
    normalizer cancels:

    $$
    \frac{p(\text{occ} \mid z)}{p(\text{free} \mid z)}
    = \frac{p(z \mid \text{occ})}{p(z \mid \text{free})} \cdot
      \frac{p(\text{occ})}{p(\text{free})}
    $$

    The new odds are the old odds times a ratio that depends only on the reading. The
    logarithm turns that product into a sum. `tests/test_occupancy_grid.py` checks that
    Lesson 1's `update` gives the same answer.

## Work it out by hand

One cell starts unknown, so $l = 0$. Two beams end in it, then a third passes through.
What is $p(\text{occupied})$ after each beam?

??? success "Answer"

    | beam | log-odds | $p(\text{occupied})$ |
    |---|---|---|
    | hit | $0 + 0.85 = 0.85$ | 0.70 |
    | hit | $0.85 + 0.85 = 1.69$ | 0.84 |
    | passed through | $1.69 - 0.41 = 1.29$ | 0.78 |

    (The sums use unrounded numbers.) One contradicting beam lowers the belief a little, but it does
    not erase two earlier hits.

## The code

The room is a drawing, so you can change it with the keyboard. `to_cell` turns metres into cell indices:

```python title="examples/occupancy_grid.py"
--8<-- "occupancy_grid.py:world"
```

The simulated lidar walks along every beam until it meets an obstacle:

```python
--8<-- "occupancy_grid.py:scan"
```

The sensor model is three numbers, and two functions convert between the two scales:

```python
--8<-- "occupancy_grid.py:logodds"
```

The mapping step follows each beam and adds its evidence to the cells:

```python
--8<-- "occupancy_grid.py:update"
```

## Run it

```bash
python examples/occupancy_grid.py
```

[Run in browser](https://robonn-club.github.io/guidebook/lab/notebooks/index.html?path=5-occupancy-grid.ipynb){ .md-button }

The program draws `#` for occupied, `.` for free and a blank for unknown. After the whole drive it prints:

```text
After 72 scans: 99% of the cells known, 100.0% of those right
########################################
#..................#...................#
#..................#...................#
#..................#...................#
#.... ###..........#..........####.....#
#....   #..........#..........#  #.....#
#....####..........#..........####.....#
#......................................#
#......................................#
#......................................#
#......................................#
#......................................#
#..................#...................#
#..................#...................#
#............###...#.....##............#
#............# #...#.....##............#
#............# #...#.....##............#
#..................#...................#
#..................#...................#
########################################
```

The robot never learns what is inside the crates, because no beam gets there. A good map says
"unknown" in such places instead of guessing.

## What a wrong pose does to the map

So far, the robot knew its pose exactly. Now it relies on its wheels, and each step adds a heading
error of about 2°. The lidar is as good as before:

```text
Same drive, but the robot's believed heading drifts (final position error 0.5 m)
96% of the cells known, 84.7% of those right
```

![Three maps of the same two rooms: after one scan, after 72 scans with known poses, and with drifting poses](assets/og_maps-light.svg#only-light)
![Three maps of the same two rooms: after one scan, after 72 scans with known poses, and with drifting poses](assets/og_maps-dark.svg#only-dark)

The walls on the right bend and double, and a wall blocks part of the free space. The map looks sharp and
is wrong. The robot needs a map to find its pose, and it needs its pose to draw a map.

Solving both at once is called **SLAM**, *simultaneous localization and mapping*. The
[SLAM](../courses/7_slam/README.md) page shows where to learn it.

## Common mistakes

| Mistake | What you will see |
|---|---|
| Marking the end of a beam that hit nothing | A ring of false obstacles 4 m around the robot |
| Marking the end cell as *free* too | Walls need twice as many hits to become certain, because each hit is partly cancelled |
| Swapping `grid[iy, ix]` and `grid[ix, iy]` | The map is mirrored along its diagonal, or the program stops with an index error |
| Placing the end exactly on the surface | Noise puts half the hits in the free cell in front of the wall, so walls look ragged. `MARGIN` prevents this |
| Mapping with poses from odometry alone | Double and bent walls, as in the figure above |

## Check yourself

??? question "1. Why is there no predict step?"
    Predict describes how the state changes between readings. Here the state is the room, and it does
    not move. If people walk through it, this assumption breaks: the exercise below shows one remedy.

??? question "2. A cell has log-odds 0. Has the robot never seen it?"
    Probably, but not certainly. Evidence for and against could also cancel. To tell the two apart, count the
    beams that touched each cell.

??? question "3. The robot stands still and scans a wall 1,000 times. What happens to the wall's cells?"
    Their log-odds keep growing, and the robot becomes almost certain. That is too confident, because
    repeated readings from one place share the same errors. It is the Markov assumption from Lesson 1 again.

## Exercises

1. **A map that can change its mind:** a door stays closed for 100 beams, then it opens. How many
   beams must pass through before the map shows it as free? Limit the log-odds to ±3.5 and count again.
2. **A blurry lidar:** set `RANGE_STD` to 0.3. Which walls suffer most? Which number in the sensor model
   would you change?
3. **Fewer beams:** use 12 beams instead of 120. How much of the rooms does the robot still map, and
   where are the holes?
4. **Your own room:** redraw `ROOM` as your own room and choose new corners in `tour`.

### Check your answer to Exercise 1

Write the limited update in `examples/exercises/lesson_5.py`:

```python title="examples/exercises/lesson_5.py"
--8<-- "exercises/lesson_5.py:stub"
```

```bash
python examples/exercises/check.py 5
```

??? success "Expected result and solution"

    ```text
    Correct! After 100 hits, the cell turns free after 9 beams with the limit, and after 209 without it.
    ```

    ```python
    --8<-- "exercises/solutions.py:lesson_5"
    ```

    OctoMap, a widely used 3D mapping library, limits its log-odds for the same reason.

## Go deeper

- **Video:** [Occupancy Grid in 5 minutes](https://www.youtube.com/watch?v=8ckhPViqneg) and the full
  lecture [Occupancy Grid Maps](https://www.youtube.com/watch?v=v-Rm9TUG9LA), both by Cyrill Stachniss
  (Universität Bonn).
- **Textbook:** Thrun, Burgard & Fox, *Probabilistic Robotics* (MIT Press, 2005), Chapter 9
  *Occupancy Grid Mapping* derives the log-odds update.
- **An early paper:** A. Elfes, "Using occupancy grids for mobile robot perception and navigation,"
  *Computer* 22(6), 1989, [doi:10.1109/2.30720](https://doi.org/10.1109/2.30720).
- **In 3D:** A. Hornung et al.,
  [OctoMap: An Efficient Probabilistic 3D Mapping Framework](https://doi.org/10.1007/s10514-012-9321-0),
  *Autonomous Robots*, 2013.
- **More resources:** the [Mapping](../courses/6_mapping/README.md) course page.

[Next: plan a path and follow it :material-arrow-right:](6-plan-and-follow.md){ .md-button .md-button--primary }
