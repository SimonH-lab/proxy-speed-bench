# Proxy Speed Bench

Quick CLI to measure connect time, TTFB (time to first byte), and approximate throughput against a URL with or without a proxy.

## Features
- HTTP/HTTPS support
- Optional proxy (http://user:pass@host:port)
- Summary metrics: connect, ttfb, total, bytes, approx MB/s

## Install
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python proxy_speed_bench.py --url https://speed.hetzner.de/10MB.bin
python proxy_speed_bench.py --url https://speed.hetzner.de/10MB.bin --proxy http://user:pass@host:8000
```

## Notes
- Use files that permit test downloads (e.g., provider test files).
- Run multiple times and average for better signal.