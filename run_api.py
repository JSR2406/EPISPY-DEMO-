#!/usr/bin/env python3
"""Run the fictional research API locally; no legacy environment or access logs."""
import argparse
import uvicorn

def main():
    parser = argparse.ArgumentParser(description="EpiSPY fictional research reviewer")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--reload", action="store_true")
    args = parser.parse_args()
    uvicorn.run("src.api.main:app", host="127.0.0.1", port=args.port,
                reload=args.reload, access_log=False)

if __name__ == "__main__":
    main()
