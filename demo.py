
import logging
import subprocess
from typing import Sequence

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

ALLOWED_COMMANDS = {"python", "git", "echo"}


def run(cmd: Sequence[str], timeout: int = 10):
    """Execute an approved command safely without using a shell."""

    if not cmd:
        raise ValueError("Command cannot be empty")

    if cmd[0] not in ALLOWED_COMMANDS:
        raise ValueError(f"Command not allowed: {cmd[0]}")

    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero")

    try:
        logger.info("Executing command: %s", cmd[0])

        result = subprocess.run(
            list(cmd),
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False
        )

        if result.returncode != 0:
            logger.error("Command failed: %s", result.stderr)

        return result

    except subprocess.TimeoutExpired:
        logger.error("Command timed out")
        raise

    except OSError:
        logger.exception("Unable to execute command")
        raise


def main():
    """Run a basic demonstration."""

    result = run(["python", "--version"])
    print("Output:", result.stdout or result.stderr)
    print("Return code:", result.returncode)


if __name__ == "__main__":
    main()
