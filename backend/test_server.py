import unittest
from urllib.request import urlopen, Request
from urllib.error import HTTPError
import json
import threading
from http.server import ThreadingHTTPServer
from server import Handler

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:%d" % cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=3)

    def get_json(self, path):
        with urlopen(self.base + path, timeout=5) as response:
            return response.status, json.loads(response.read().decode())

    def test_health(self):
        status, data = self.get_json("/health")
        self.assertEqual(status, 200)
        self.assertEqual(data["status"], "ok")
        self.assertIn("not_CFD", data["classification"])

    def test_screening(self):
        status, data = self.get_json("/screening?heat_w=500&latent_heat_j_kg=2358000")
        self.assertEqual(status, 200)
        self.assertAlmostEqual(data["vapor_mass_flow_kg_s"], 500 / 2358000, places=12)

    def test_reject_invalid_heat(self):
        with self.assertRaises(HTTPError) as caught:
            urlopen(self.base + "/screening?heat_w=-1", timeout=5)
        self.assertEqual(caught.exception.code, 400)

    def test_cors_allowed_origin(self):
        request = Request(
            self.base + "/health",
            headers={"Origin": "https://swipswaps.github.io"}
        )
        with urlopen(request, timeout=5) as response:
            self.assertEqual(
                response.headers.get("Access-Control-Allow-Origin"),
                "https://swipswaps.github.io"
            )

    def test_cors_rejects_unknown_origin(self):
        request = Request(
            self.base + "/health",
            headers={"Origin": "https://example.invalid"}
        )
        with self.assertRaises(HTTPError) as caught:
            urlopen(request, timeout=5)
        self.assertEqual(caught.exception.code, 403)

if __name__ == "__main__":
    unittest.main(verbosity=2)
