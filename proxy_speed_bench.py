import argparse, time, httpx

def human_mb_s(bytes_downloaded, elapsed):
    if elapsed <= 0:
        return 0.0
    return (bytes_downloaded / (1024*1024)) / elapsed

def main():
    p = argparse.ArgumentParser(description="Measure connect, TTFB, total, and throughput.")
    p.add_argument("--url", required=True, help="Target URL (use a test file endpoint)")
    p.add_argument("--proxy", help="Proxy URL, e.g. http://user:pass@host:port")
    p.add_argument("--timeout", type=float, default=60.0)
    args = p.parse_args()

    proxies = {"all://": args.proxy} if args.proxy else None

    connect_start = time.perf_counter()
    with httpx.Client(proxies=proxies, timeout=args.timeout, follow_redirects=True) as client:
        # Establish connection & send request
        r = client.build_request("GET", args.url)
        send_ts = time.perf_counter()
        resp = client.send(r, stream=True)
        connect_time = send_ts - connect_start

        # First byte
        ttfb_start = time.perf_counter()
        first = next(resp.iter_bytes(), b"")
        ttfb = time.perf_counter() - ttfb_start

        # Remainder
        downloaded = len(first)
        start_total = send_ts
        for chunk in resp.iter_bytes():
            downloaded += len(chunk)
        total = time.perf_counter() - start_total

    print(f"connect: {connect_time:.3f}s  ttfb: {ttfb:.3f}s  total: {total:.3f}s  bytes: {downloaded}  approx_speed: {human_mb_s(downloaded, total):.2f} MB/s")

if __name__ == "__main__":
    main()