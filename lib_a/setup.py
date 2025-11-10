from setuptools import setup
import subprocess

if __name__ == "__main__":
    output = subprocess.run(
        ["git", "update-index", "--really-refresh"],
        capture_output=True,
        encoding="utf8",
    )

    if output.returncode not in [0, 1]:
        raise RuntimeError(
            f"failed to run git, stderr={output.stderr}, stdout={output.stdout}"
        )

    output = subprocess.run(
        ["git", "diff-index", "HEAD", "--"],
        capture_output=True,
        encoding="utf8",
    )
    if output.returncode != 0:
        raise RuntimeError(
            f"failed to run git, stderr={output.stderr}, stdout={output.stdout}"
        )

    setup()
