"""ComfyUI-Human3R-Deps — a no-op helper pack.

It registers no nodes. Its sole purpose is to make ComfyUI-Manager run
`pip install -r requirements.txt` (which it does on "Install via Git URL"),
installing the Python dependencies that ComfyUI-Human3R needs at runtime
(smplx, roma, ...). Needed because a manually-uploaded node folder does NOT
get its requirements auto-installed on RunComfy.

Install this via Manager → Install via Git URL, restart, then ComfyUI-Human3R
will import its deps successfully. After it works, Cloud Save to persist.
"""

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
