
"""Workspace randomization for SO-101 pick-and-place."""

import random
from pathlib import Path

import yaml


def load_config(config_path=None):
    if config_path is None:
        config_path = (
            Path(__file__).resolve().parents[1]
            / "configs"
            / "station.yaml"
        )

    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def generate_layout(config, seed=None):
    rng = random.Random(seed)
    limits = config["randomization"]

    return {
        "cube": {
            "x": rng.uniform(*limits["cube_x"]),
            "y": rng.uniform(*limits["cube_y"]),
            "yaw_deg": rng.uniform(*limits["cube_yaw_deg"]),
        },
        "tray": {
            "x": rng.uniform(*limits["tray_x"]),
            "y": rng.uniform(*limits["tray_y"]),
            "yaw_deg": rng.uniform(*limits["tray_yaw_deg"]),
        },
        "surface": rng.choice(limits["surface"]),
    }


if __name__ == "__main__":
    config = load_config()
    layout = generate_layout(config, seed=42)
    print(layout)
