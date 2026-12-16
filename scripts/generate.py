
"""Generate synthetic demonstration records for testing."""

import sys
from pathlib import Path
from uuid import uuid4

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from nwaves_hackathon.layout import (
    load_config,
    generate_layout,
)
from nwaves_hackathon.recorder import EpisodeRecorder
from nwaves_hackathon.to_lerobot import convert_episodes


def main():
    config = load_config()

    run_id = uuid4().hex[:8]
    output_dir = Path("datasets/synthetic") / run_id

    recorder = EpisodeRecorder(output_dir)

    for episode_id in range(5):
        layout = generate_layout(
            config, seed=episode_id
        )

        recorder.start_episode(episode_id)

        for frame in range(20):
            observation = {
                "layout": layout,
                "frame": frame,
                "synthetic": True,
            }

            action = [0.0] * 6

            recorder.record(observation, action)

        path = recorder.save_episode(success=False)
        print(f"Saved synthetic episode: {path}")

    result = convert_episodes(
        input_dir=output_dir,
        output_file=(
            output_dir / "demonstrations.jsonl"
        ),
    )

    print("Dataset generation complete.")
    print(result)


if __name__ == "__main__":
    main()
