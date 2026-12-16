
# SO-101 Simulation-to-Real Training

## Project Overview

Team Vayu Astra developed a robotic manipulation
workflow for the NWaves Physical AI Buildathon.

The objective was to perform pick-and-place tasks
using the SO-101 robotic arm through simulation,
demonstration collection, and imitation learning.

## Technologies

- NVIDIA Isaac Sim
- NVIDIA Isaac Lab
- Python
- YAML
- LeRobot
- Action Chunking Transformer (ACT)
- SO-101 robotic arm
- Leader-follower teleoperation
- Camera-based observations

## Training Workflow

1. Configure the robotic simulation environment.
2. Randomize cube and tray positions.
3. Collect simulated demonstrations.
4. Record physical robot demonstrations.
5. Prepare observation and action datasets.
6. Train an imitation learning policy.
7. Evaluate the policy in simulation.
8. Transfer and evaluate on physical hardware.

## Buildathon Demonstrations

| Dataset | Reported Episodes |
|---|---:|
| Successful simulation demonstrations | 20 |
| Physical robot demonstrations | 30 |
| Total demonstrations | 50 |

Physical demonstration counts do not represent
a verified autonomous task success rate.

## Imitation Learning

Action Chunking Transformer (ACT) learns
robotic actions from demonstration data.

The approach uses observations and demonstrated
actions to learn manipulation behaviour.

## Simulation-to-Real Challenges

- Camera viewpoint differences
- Joint calibration
- Object position variations
- Lighting conditions
- Gripper alignment
- Physical friction and contact dynamics
- Differences between simulated and real hardware

## Repository Reference Pipeline

The reconstructed repository includes:

- Workspace randomization
- Episode recording
- Intermediate JSONL dataset conversion
- Synthetic data generation
- Automated testing infrastructure

## Running the Reference Pipeline

Install the dependencies:

    pip install -r requirements.txt

Generate synthetic demonstration records:

    python scripts/generate.py

Run automated tests once available:

    python -m pytest tests/

## Validation Status

The original buildathon demonstration counts
are historical project records.

The reconstructed repository code is intended
for documentation and pipeline testing.

Synthetic records are not actual robotic
demonstrations or successful simulation runs.

Native Isaac Lab integration, LeRobot dataset
integration, trained model checkpoints, and
end-to-end hardware validation are not included
in the current reference implementation.
