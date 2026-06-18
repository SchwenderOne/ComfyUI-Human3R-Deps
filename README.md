# ComfyUI-Human3R-Deps

A **dependency installer** for [ComfyUI-Human3R](https://github.com/SchwenderOne/ComfyUI-Human3R-RunComfy).
It contains **no nodes** — only a `requirements.txt`.

## Why
On RunComfy, a custom-node folder you **upload manually** does not get its
`requirements.txt` auto-installed (only ComfyUI-Manager's *Install via Git URL*
runs pip). So ComfyUI-Human3R fails at run time with `No module named 'smplx'`.

## Use
1. ComfyUI-Manager → **Install via Git URL** → paste this repo's URL.
2. Let it pip-install (smplx, roma, scipy, accelerate, …).
3. **Restart** ComfyUI.
4. Run your Human3R workflow — the imports now resolve.
5. **Cloud Save** to persist the environment.

torch/torchvision are intentionally not listed — never change RunComfy's pinned torch.
