
"""Automated tests for the NWaves reference pipeline."""

import json

from nwaves_hackathon.layout import (
    load_config,
    generate_layout,
)
from nwaves_hackathon.recorder import EpisodeRecorder
from nwaves_hackathon.to_lerobot import convert_episodes


def test_config_loading():
    config = load_config()
    assert "randomization" in config


def test_layout_generation():
    config = load_config()
    layout = generate_layout(config, seed=42)

    assert "cube" in layout
    assert "tray" in layout
    assert "surface" in layout


def test_reproducible_layout():
    config = load_config()

    first = generate_layout(config, seed=42)
    second = generate_layout(config, seed=42)

    assert first == second


def test_layout_bounds():
    config = load_config()
    limits = config["randomization"]

    for seed in range(20):
        layout = generate_layout(config, seed=seed)

        for obj in ("cube", "tray"):
            for axis in ("x", "y", "yaw_deg"):
                low, high = limits[f"{obj}_{axis}"]
                assert low <= layout[obj][axis] <= high

        assert layout["surface"] in limits["surface"]


def test_episode_recorder(tmp_path):
    recorder = EpisodeRecorder(tmp_path)

    recorder.start_episode(0)
    recorder.record(
        {"synthetic": True},
        [0.0] * 6,
    )

    path = recorder.save_episode(success=False)

    assert path.exists()

    episode = json.loads(path.read_text())

    assert episode["num_frames"] == 1
    assert episode["robot"] == "SO-101"
    assert episode["success"] is False


def test_dataset_conversion(tmp_path):
    dataset_dir = tmp_path / "datasets"
    recorder = EpisodeRecorder(dataset_dir)

    recorder.start_episode(0)

    for frame in range(5):
        recorder.record(
            {"frame": frame, "synthetic": True},
            [0.0] * 6,
        )

    recorder.save_episode(success=False)

    output = tmp_path / "demonstrations.jsonl"

    result = convert_episodes(
        input_dir=dataset_dir,
        output_file=output,
    )

    assert result["episodes"] == 1
    assert result["frames"] == 5
    assert output.exists()

    records = [
        json.loads(line)
        for line in output.read_text().splitlines()
    ]

    assert len(records) == 5
    assert records[0]["frame_index"] == 0
    assert records[-1]["frame_index"] == 4
    assert all(
        record["success"] is False
        for record in records
    )
