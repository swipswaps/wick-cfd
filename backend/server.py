#!/usr/bin/env python3
"""Small loopback-only engineering screening API; not a CFD solver."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import json
import math
import os

HOST = os.environ.get("WICK_CFD_HOST", "127.0.0.1")
PORT = int(os.environ.get("WICK_CFD_PORT", "8766"))
ALLOWED_ORIGINS = {
    "https://swipswaps.github.io",
    "http://localhost",
    "http://127.0.0.1",
}

class Handler(BaseHTTPRequestHandler):
    server_version = "WickCFDLocalAPI/1.0"

    def send_json(self, status, payload, origin=None):
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if origin in ALLOWED_ORIGINS:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
            self.send_header("Access-Control-Allow-Private-Network", "true")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        origin = self.headers.get("Origin")
        if origin not in ALLOWED_ORIGINS:
            self.send_json(403, {"error": "origin_not_allowed"})
            return
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Access-Control-Max-Age", "600")
        self.send_header("Vary", "Origin")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        origin = self.headers.get("Origin")
        if origin and origin not in ALLOWED_ORIGINS:
            self.send_json(403, {"error": "origin_not_allowed"})
            return

        if parsed.path == "/health":
            self.send_json(200, {
                "status": "ok",
                "service": "wick-cfd-screening-api",
                "classification": "analytical_screening_not_CFD",
            }, origin)
            return

        if parsed.path == "/screening":
            query = parse_qs(parsed.query)
            try:
                heat = float(query.get("heat_w", ["500"])[0])
                latent = float(query.get("latent_heat_j_kg", ["2358000"])[0])
                if not math.isfinite(heat) or not math.isfinite(latent):
                    raise ValueError("non_finite")
                if heat <= 0 or heat > 5000:
                    raise ValueError("heat_w_out_of_range")
                if latent < 1_000_000 or latent > 3_000_000:
                    raise ValueError("latent_heat_out_of_range")
            except (ValueError, TypeError, IndexError) as exc:
                self.send_json(400, {
                    "error": "invalid_input",
                    "detail": str(exc),
                }, origin)
                return

            mdot = heat / latent
            self.send_json(200, {
                "classification": "ideal_latent_heat_screening_not_CFD",
                "heat_input_W": heat,
                "latent_heat_J_kg": latent,
                "vapor_mass_flow_kg_s": mdot,
                "vapor_mass_flow_kg_h": mdot * 3600.0,
                "assumptions": [
                    "steady state",
                    "all input heat becomes latent heat",
                    "no sensible heating or heat losses",
                    "no entrainment or noncondensable gas effects",
                ],
            }, origin)
            return

        self.send_json(404, {"error": "not_found"}, origin)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)

def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print("Wick CFD screening API listening on %s:%s" % (HOST, PORT), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
