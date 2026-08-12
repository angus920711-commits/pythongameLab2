# Lab 02 State Table

Configuration: `player_speed=100.0`, `max_dt=0.05`, initial player `(480, 504)`.

| Step | Input and `dt` | Predicted tick / elapsed / x / y | Calculation | Observed result | Difference and correction |
|---:|---|---|---|---|---|
| 1 | right, 0.05 | tick=1, elapsed=0.05, x=485, y=504 | Distance = 100 × 0.05 = 5; move 5 units right. | tick=1, elapsed=0.050000, x=485.000000, y=504.000000 | No difference. |
| 2 | right + up, 0.05 | tick=2, elapsed=0.10, x≈488.535534, y≈500.464466 | The normalized diagonal components are ±1/√2. Each axis changes by 5/√2 ≈ 3.535534. | tick=2, elapsed=0.100000, x=488.535534, y=500.464466 | No difference. |
| 3 | left + right, 0.05 | tick=3, elapsed=0.15, x≈488.535534, y≈500.464466 | Left and right cancel, so the direction is zero and position does not change. | tick=3, elapsed=0.150000, x=488.535534, y=500.464466 | No difference. |
| 4 | neutral, 0.20 | tick=4, elapsed=0.20, x≈488.535534, y≈500.464466 | The input is neutral and dt is limited from 0.20 to max_dt=0.05. Time advances by 0.05 but position does not change. | tick=4, elapsed=0.200000, x=488.535534, y=500.464466 | No difference. |

Explain why diagonal input must be normalized:

Without normalization, diagonal input `(1, 1)` has length `√2`, so diagonal movement would be faster than movement on one axis. Normalization changes the vector to length 1, keeping total movement speed equal in every direction.
Explain why diagonal input must be normalized:
Diagonal input must be normalized so diagonal movement is not faster than horizontal or vertical movement. Without normalization, (1, -1) has length sqrt(2), so normalization keeps the movement speed consistent.