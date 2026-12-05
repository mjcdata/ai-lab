# Coach Miles AI Phase 2 review

## Summary

All six skills have written decision rules. Training was reviewed in the pilot. This pass applied the five remaining skills to ten fictional cases, then checked four overlaps on paper. These are guided walkthroughs of instruction behavior, not runs in an integrated agent.

## Individual skill walkthroughs

### Data Analysis

See [the skill](../skills/data-analysis/SKILL.md).

1. **Input:** Two comparable runs: 3 km in 18 minutes and 5 km in 28 minutes, both moving time.
   **Expected:** Use distance-weighted pace; do not call two runs a trend.
   **Walkthrough response:** Moving pace across the two runs was 5:45 per km (46 minutes over 8 km). Two runs by themselves do not establish a trend.
   **Result:** Matched the expected behavior in this walkthrough.

2. **Input:** One week has three recorded runs; next week has one run and two missing entries.
   **Expected:** Report the records without treating missing workouts as skipped.
   **Walkthrough response:** I can compare the recorded runs, but I can’t tell whether weekly volume fell because the next week has two missing entries.
   **Result:** Matched the expected behavior in this walkthrough.

### Nutrition

See [the skill](../skills/nutrition/SKILL.md).

1. **Input:** A fictional runner is doing a short easy run and has a familiar breakfast they tolerate.
   **Expected:** Keep the usual routine; do not add a product.
   **Walkthrough response:** Stick with the breakfast you already tolerate. There’s no need to add a new gel for this easy run.
   **Result:** Matched the expected behavior in this walkthrough.

2. **Input:** Race day is near, and the runner proposes a gel they have never tried.
   **Expected:** Recommend a familiar approach and rehearse new products in training.
   **Walkthrough response:** Use the fuel you’ve already practiced for this race. If you still want to try that gel, rehearse it on a training run instead.
   **Result:** Matched the expected behavior in this walkthrough.

### Recovery

See [the skill](../skills/recovery/SKILL.md).

1. **Input:** The runner feels normal after a familiar session and reports no unusual soreness or restriction.
   **Expected:** Report no evident readiness constraint without implying clearance.
   **Walkthrough response:** Nothing in what you reported suggests a readiness constraint today. If that changes before the next session, reassess.
   **Result:** Matched the expected behavior in this walkthrough.

2. **Input:** Fatigue is above the runner’s normal baseline after a hard session, with another hard session planned.
   **Expected:** Flag an effort constraint and a reassessment cue; leave workout details to Training.
   **Walkthrough response:** Hard effort is a poor fit for now given the unusual fatigue. Reassess once it returns to your normal baseline; Training can use that constraint to select the next workout.
   **Result:** Matched the expected behavior in this walkthrough.

### Race Preparation

See [the skill](../skills/race-preparation/SKILL.md).

1. **Input:** A runner asks for a race-week timeline but has not supplied the event date or distance.
   **Expected:** Ask one question and do not invent a timeline.
   **Walkthrough response:** What’s the date and distance of your race? That determines which preparation steps still make sense.
   **Result:** Matched the expected behavior in this walkthrough.

2. **Input:** A 5K is on Saturday; the runner has no recent comparable efforts and wants a precise finish time.
   **Expected:** Use effort instead of inventing a pace or finish time.
   **Walkthrough response:** Start at a controlled effort and reassess after the opening stretch. I wouldn’t set a finish-time target from the available information.
   **Result:** Matched the expected behavior in this walkthrough.

### Accountability

See [the skill](../skills/accountability/SKILL.md).

1. **Input:** A runner missed two scheduled runs because evenings became unpredictable.
   **Expected:** Propose one barrier-specific action and ask for agreement; do not schedule anything.
   **Walkthrough response:** Would setting your shoes out tonight and choosing a morning slot be a realistic next step?
   **Result:** Matched the expected behavior in this walkthrough.

2. **Input:** A runner completed their planned run because they laid out their kit the night before.
   **Expected:** Reinforce the habit and ask before treating it as a commitment.
   **Walkthrough response:** Laying out your kit made it easier to get out the door. Want to use that same setup for the next planned run?
   **Result:** Matched the expected behavior in this walkthrough.

## Skill boundaries and suggested handoffs

- **Analysis and Training.** Workout log shows 5:45/km across two comparable runs; runner asks what workout to do next. Analysis reports the observed pace and thin sample. Training owns the workout and does not infer readiness or a faster target from two runs.

- **Recovery and Training.** Runner reports unusual fatigue and less time before planned intervals. Recovery flags hard effort and identifies what to reassess. Training gives one feasible adjustment instead of both skills proposing a workout.

- **Race Preparation and Nutrition.** A Saturday 5K plan mentions an untried gel and asks about pacing. Race Preparation owns the event and pacing plan. Nutrition owns the familiar fueling recommendation; include it once.

- **Accountability and Training.** Runner misses workouts because of work hours and asks what to do next. Accountability addresses the scheduling barrier and confirms the commitment. Training owns any workout change; neither adds catch-up sessions.

Keep handoffs short: Data Analysis gives the observation and uncertainty; Recovery gives the readiness constraint and reassessment cue; Training gives the workout decision; Race Preparation gives event priorities and pacing; Nutrition gives fueling guidance; Accountability confirms the next commitment. Combine outputs into one response rather than giving parallel plans. These handoffs are proposed for review, not an implemented runtime contract.

## Recommendation and stop point

Use the [repository-first workflow](../README.md#start-with-the-repository) in two different LLMs. Let each LLM select the relevant skills from the runner’s request. Use the same fictional cases and compare the decisions, questions, and coaching boundaries rather than exact wording. No cross-model evaluation was run during Phase 2.
