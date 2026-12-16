
# AstraX | Vayu Astra

### AI-Powered SO-101 Robotic Manipulation System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Robotics](https://img.shields.io/badge/Robotics-SO--101-orange)
![Physical AI](https://img.shields.io/badge/Physical-AI-purple)
![Isaac Lab](https://img.shields.io/badge/NVIDIA-Isaac_Lab-76B900)
![LeRobot](https://img.shields.io/badge/LeRobot-ACT-yellow)
![Tests](https://github.com/venkateshchikkaraddi5-lab/Vayu-Astra-NWaves-Buildathon/actions/workflows/python-tests.yml/badge.svg)

## Achievement

- 2nd Place - NWaves Physical AI Buildathon 2026
- Team: Vayu Astra
- Institution: Don Bosco Institute of Technology, Bengaluru

## Project Overview

AstraX is a Physical AI robotic manipulation project
developed using the SO-101 robotic arm, simulation,
imitation learning, and simulation-to-real techniques.

The project focuses on autonomous pick-and-place
operations through demonstration-based learning
and randomized workspace configurations.

## Key Features

- SO-101 robotic arm manipulation
- Physics-based robotic simulation
- Randomized cube and tray positions
- Leader-follower teleoperation
- Robotic demonstration recording
- Camera-based observations
- ACT imitation learning
- Simulation-to-real transfer
- Automated Python pipeline testing

## Technology Stack

| Technology | Application |
|---|---|
| NVIDIA Isaac Sim | Robotic simulation |
| NVIDIA Isaac Lab | Robot learning environment |
| SO-101 | Physical robotic manipulation |
| LeRobot | Robot learning framework |
| ACT | Imitation learning architecture |
| Python | Software development |
| YAML | Workspace configuration |
| PyTorch | Machine learning |
| GitHub Actions | Automated validation |
| pytest | Software testing |

## System Architecture

```mermaid
flowchart TD
    A[Workspace Configuration] --> B[Robotic Simulation]
    B --> C[Demonstration Collection]
    D[Physical Robot Teleoperation] --> C
    C --> E[Dataset Preparation]
    E --> F[ACT Imitation Learning]
    F --> G[Policy Evaluation]
    G --> H[Sim-to-Real Deployment]
    H --> I[Physical Pick and Place]
```

## Buildathon Demonstrations

| Category | Reported Episodes |
|---|---:|
| Successful simulated demonstrations | 20 |
| Physical robot demonstrations | 30 |
| Total demonstrations | 50 |

Physical demonstration counts are not equivalent
to autonomous task success rates.

## Repository Structure

```text
Vayu-Astra-NWaves-Buildathon/
├── .github/workflows/
│   └── python-tests.yml
├── configs/
│   └── station.yaml
├── docs/
│   └── TRAINING.md
├── nwaves_hackathon/
│   ├── __init__.py
│   ├── layout.py
│   ├── recorder.py
│   └── to_lerobot.py
├── scripts/
│   └── generate.py
├── tests/
│   └── test_project.py
├── .gitignore
├── README.md
├── requirements.txt
└── Robotic-Arm-WinnersPPT.pdf
```

## Reference Pipeline Installation

```bash
pip install -r requirements.txt
```

## Generate Synthetic Test Data

```bash
python scripts/generate.py
```

## Run Automated Tests

```bash
python -m pytest tests/ -v
```

The automated tests validate configuration loading,
workspace randomization, reproducibility, position
bounds, episode recording, and dataset conversion.

## Project Documentation

- [Original Buildathon Presentation](Robotic-Arm-WinnersPPT.pdf)
- [Training Documentation](docs/TRAINING.md)
- [Automated Test Results](https://github.com/venkateshchikkaraddi5-lab/Vayu-Astra-NWaves-Buildathon/actions)

## Implementation Status

This repository contains a reconstructed reference
implementation of the project's data processing
and workspace randomization pipeline.

The original buildathon work is documented in
the attached presentation.

Synthetic test data is not actual robot training data.
The complete original simulator, trained model weights,
native LeRobot integration, and physical deployment
software are not included in this repository.

## Future Development

- Advanced multimodal robotic perception
- Adaptive robotic manipulation
- Reinforcement learning
- Vision-language-action models
- Edge AI deployment
- Autonomous failure recovery
- Industrial robotic applications

## Developed By

**Team Vayu Astra**

Don Bosco Institute of Technology, Bengaluru, India

Physical AI | Robotics | Embedded Systems |
Artificial Intelligence | Autonomous Systems

