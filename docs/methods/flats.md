# M3: from rooms to flats

Code: `src/ulpin3d/delineation/`. Measured in E7.

## Problem

Plans show rooms. Property needs flats. When the plan names the flat of each room, the plan decides. Often it does not.

## Method

1. **Graph.** Rooms are nodes; rooms closer than 60 cm are linked. Each link knows the thickness of the wall between the rooms, the length they share and
   the doors in it. Walls between flats are typically twice as thick as walls inside one (28 against 14 cm in our data).
2. **Scores.** A graph neural network gives each link the probability that both rooms belong to one flat, and each room the probability that it is a common
   area. It sees the whole storey, learned from 9,248 Swiss storeys, and also works when labels or doors are missing.
3. **Optimiser.** Scores contradict each other: A belongs to B, B to C, but A not to C. An integer program (correlation clustering) finds the grouping with
   the best total score that is free of contradictions. A test compares it with all possible groupings on small cases.
4. **Confidence.** A second small model, fitted on other homes, says how often proposals like this one were exactly right. For plans without wall thickness
   nothing was measured, so no confidence is given.

The result is a proposal. An examiner confirms it.

## Results

On 10,066 flats at sites the model had not seen, 94.0% are recovered exactly when the plan shows labels and doors, and 76.1% from room shapes alone. The best
simple rule reaches 54.3% and 10.2%. The optimiser adds 9.7 to 18.0 points to the network.

**Never measured on Indian plans.**
