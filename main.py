import numpy as np
from reachy_mini import ReachyMini
from reachy_mini.utils import create_head_pose
from reachy_mini.utils.interpolation import InterpolationTechnique


def reset_target(mini: ReachyMini):
    mini.goto_target(
        head=create_head_pose(z=0, mm=True),  # Up 10mm
        antennas=np.deg2rad([0, 0]),  # Antennas out
        body_yaw=np.deg2rad(0),  # Turn body
        duration=1.0,
        method=InterpolationTechnique.MIN_JERK,  # Smooth acceleration
    )


with ReachyMini(media_backend="no_media") as mini:
    reset_target(mini)

    # Move https://huggingface.co/docs/reachy_mini/SDK/python-sdk#basic-control--gototarget-
    for _ in range(3):
        mini.goto_target(
            head=create_head_pose(roll=20),  # Up 10mm
            duration=1.0,
        )

        mini.goto_target(
            head=create_head_pose(roll=-20),  # Up 10mm
            duration=1.0,
        )

    reset_target(mini)
