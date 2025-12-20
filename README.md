# PerchFalcon

# 🛸 Drone Simulation Environments (PyBullet)

This repository contains a collection of **modular PyBullet environments** for simulating a quadrotor drone under progressively complex scenarios.

The environments are intentionally designed as **base / skeleton environments**:
- ✅ Physics and geometry only
- ❌ No PID control yet
- ❌ No Reinforcement Learning yet

Control and learning logic will be added incrementally on top of these environments.

## 📁 Project Structure

```text
envs/
│
├── base_env.py              # Core drone + physics environment
├── hover_wind_env.py        # Drone affected by wind
├── point_to_point_env.py    # Drone + target point (no navigation logic yet)
├── rough_terrain_env.py     # Drone over uneven terrain
├── obstacle_env.py          # Drone with spread-out obstacles
├── perch_env.py             # Drone + static perch (branch)
├── perch_wind_env.py        # Perch + wind disturbances
├── moving_perch_env.py      # Moving / oscillating perch

