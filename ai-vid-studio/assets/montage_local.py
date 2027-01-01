"""Local Codex tools for Blender clips. No provider discovery or cloud execution."""
from pathlib import Path
import sys

from mcp.server.fastmcp import FastMCP

sys.path.insert(0, str(Path(__file__).resolve().parent / "OpenMontage"))
from tools.video.video_stitch import VideoStitch

server = FastMCP("OpenMontage Local")
workspace = Path.home() / "Documents" / "AI VID"


def media_path(value: str, output: bool = False) -> Path:
    path = Path(value).resolve()
    if not path.is_relative_to(workspace) or path.suffix.lower() not in {".mov", ".mp4", ".mkv"}:
        raise ValueError("Use a local video in AI VID")
    if output:
        if path.parent == workspace or path.exists() or path.is_symlink():
            raise ValueError("Choose a new file inside a project")
    elif not path.is_file():
        raise FileNotFoundError(path)
    return path


@server.tool()
def assemble_blender_clips(clips: list[str], output_mp4: str, transition: str = "cut") -> dict:
    """Join local Blender or NodeTool renders using OpenMontage FFmpeg. Use absolute paths."""
    if len(clips) < 2 or transition not in ("cut", "fade", "crossfade"):
        raise ValueError("Use at least two clips and cut, fade or crossfade")
    output = media_path(output_mp4, output=True)
    if output.suffix.lower() != ".mp4":
        raise ValueError("Expected MP4 output")
    result = VideoStitch().execute(dict(operation="stitch", clips=[str(media_path(c)) for c in clips],
                                        output_path=str(output), transition=transition))
    if not result.success:
        raise RuntimeError(result.error)
    return result.data


if __name__ == "__main__":
    server.run(transport="stdio")
