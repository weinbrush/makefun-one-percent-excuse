# The One Percent Excuse

One line: the excuse a laptop gives as it dies at one percent battery.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `entry.txt` (one line, under 200 characters).
Standard library only, no network, deterministic.
