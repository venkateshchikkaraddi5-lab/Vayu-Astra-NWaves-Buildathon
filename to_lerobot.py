
"""Prepare recorded episodes for LeRobot integration."""

import json
from pathlib import Path


def convert_episodes(
    input_dir="datasets",
    output_file="processed/demonstrations.jsonl",
):
    input_dir = Path(input_dir)
    output_file = Path(output_file)

    episodes = sorted(input_dir.glob("episode_*.json"))

    if not episodes:
        raise FileNotFoundError("No recorded episodes found.")

    output_file.parent.mkdir(parents=True, exist_ok=True)

    frame_count = 0

    with output_file.open("w", encoding="utf-8") as output:
        for episode_index, path in enumerate(episodes):
            with path.open("r", encoding="utf-8") as file:
                episode = json.load(file)

            for frame_index, frame in enumerate(episode["frames"]):
                record = {
                    "episode_index": episode_index,
                    "frame_index": frame_index,
                    "timestamp": frame["timestamp"],
                    "observation": frame["observation"],
                    "action": frame["action"],
                    "task": episode["task"],
                    "success": episode["success"],
                }

                output.write(json.dumps(record) + "\n")
                frame_count += 1

    return {
        "episodes": len(episodes),
        "frames": frame_count,
        "output": str(output_file),
    }


if __name__ == "__main__":
    print(convert_episodes())
