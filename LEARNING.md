# Eight clocks and a misleading average

Draw eight small clock faces. On four, point the hand one degree above the horizontal to the left. On the other four, point it one degree below. Are the hands aligned? If you average the signed angles +179° and −179°, your answer points to the right.

This ten-minute exercise explains the calculation behind the [three synthetic demonstrations](docs/demo/README.md). No human measurements enter the exercise.

## Average the arrows

A hand at angle θ represents the unit vector (cos θ, sin θ). Average those two coordinates separately. The length of the answer, called coherence here, runs from zero to one. Our eight vertical components cancel. The mean horizontal component is −cos 1°, so the length is about **0.99985**. The mean direction points left, as the drawing suggests.

| Eight arrows | Prediction before running the code | Recorded coherence |
|---|---|---:|
| All horizontal to the right | No cancellation | 1.000000 |
| Equally spaced from −90° to +90°, including both ends | Vertical components cancel, positive horizontal sum remains | 0.547661 |
| Equally spaced round a full circle, with no repeated endpoint | Every arrow has an opposite | 0.000000 |

Compare the [stored values](docs/demo/output.json) with the output of `python scripts/readme_demo.py` from the root after following the [setup instructions](README.md#quickstart). Floating point arithmetic may leave a small residual in the final case.

## Change the question

The middle arrangement also produces a displayed logistic output of 0.492983. The chosen mapping puts its midpoint at coherence 0.55. Moving that midpoint changes the output even while all eight arrows stay still. A fitted relationship to any observed outcome would require separate evidence. The demonstration tests the mathematics of the summary.

**Try it.** Give four hands angle 0° and four angle 180°. Compare this pattern with the full circle. Can a second calculation distinguish them? What if you rotate every hand by 37°?

<details>
<summary>Check your reasoning</summary>

Both means have length zero in exact arithmetic. Double each angle before averaging. The first pattern now has all hands at 0° modulo 360° and length one. The circle gives the four compass directions twice each and length zero. Rotating all hands rotates each mean vector by a common angle (twice that angle for the second calculation), preserving both lengths. A single summary can erase structure.

For credit, explain the cancellation, give both doubled results and state why neither calculation validates a theory of consciousness. Use invented angles only. Follow the [data boundary](PUBLIC_PRIVATE_BOUNDARY.md).

</details>
