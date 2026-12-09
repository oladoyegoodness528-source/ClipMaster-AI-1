
import subprocess
import os

MIN_CLIP_SECONDS = 10
MAX_CLIP_SECONDS = 1200


def get_video_duration(video_path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            video_path
        ],
        capture_output=True,
        text=True,
        check=True
    )
    return float(result.stdout.strip())


def create_clip(
    input_path,
    output_path,
    start_time,
    duration,
    vertical=False
):
    if not os.path.isfile(input_path):
        raise FileNotFoundError("Input video not found.")

    if duration < MIN_CLIP_SECONDS or duration > MAX_CLIP_SECONDS:
        raise ValueError("Clip must be between 10 seconds and 20 minutes.")

    video_duration = get_video_duration(input_path)

    if start_time < 0 or start_time + duration > video_duration:
        raise ValueError("Selected clip exceeds video duration.")

    command = [
        "ffmpeg",
        "-y",
        "-ss", str(start_time),
        "-i", input_path,
        "-t", str(duration),
    ]

    if vertical:
        command += [
            "-vf",
            "scale=1080:1920:force_original_aspect_ratio=decrease,"
            "pad=1080:1920:(ow-iw)/2:(oh-ih)/2",
        ]

    command += [
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "23",
        "-c:a", "aac",
        "-movflags", "+faststart",
        output_path
    ]

    subprocess.run(command, check=True)

    return output_path


print("ClipMaster AI video engine loaded successfully.")
