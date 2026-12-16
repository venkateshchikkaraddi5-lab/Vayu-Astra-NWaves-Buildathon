
"""Reference episode recorder for SO-101 demonstrations."""

import json
import time
from pathlib import Path


class EpisodeRecorder:
    def __init__(self, output_dir="datasets"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.frames = []
        self.episode_id = None
        self.start_time = None

    def start_episode(self, episode_id):
        self.episode_id = episode_id
        self.frames = []
        self.start_time = time.monotonic()

    def record(self, observation, action):
        if self.start_time is None:
            raise RuntimeError("Start an episode first.")

        self.frames.append({
            "timestamp": time.monotonic() - self.start_time,
            "observation": observation,
            "action": action,
        })

    def save_episode(self, success=False):
        if self.start_time is None:
            raise RuntimeError("No active episode.")

        episode = {
            "episode_id": self.episode_id,
            "robot": "SO-101",
            "task": "pick_and_place",
            "success": bool(success),
            "num_frames": len(self.frames),
            "frames": self.frames,
        }

        path = self.output_dir / (
            f"episode_{self.episode_id}.json"
        )

        with path.open("x", encoding="utf-8") as file:
            json.dump(episode, file, indent=2)

        self.start_time = None
        return path
