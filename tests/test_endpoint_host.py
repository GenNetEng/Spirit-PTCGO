import importlib
import os
import unittest
from types import SimpleNamespace
from unittest import mock

from spirit import config
from spirit.packets.handlers.handshake import HandshakeHandler


def _handler(peer, sockname="10.0.0.5"):
    h = HandshakeHandler.__new__(HandshakeHandler)
    h.client = SimpleNamespace(
        addr=(peer, 1234),
        writer=SimpleNamespace(get_extra_info=lambda _k: (sockname, 39389)),
    )
    return h


class EndpointHostTests(unittest.TestCase):
    def test_private_client_gets_dialed_address_by_default(self):
        with mock.patch.object(config, "PUBLIC_HOST", "play.example"):
            self.assertEqual(_handler("192.168.1.9")._endpoint_host(), "10.0.0.5")

    def test_public_client_gets_public_host(self):
        with mock.patch.object(config, "PUBLIC_HOST", "play.example"):
            self.assertEqual(_handler("8.8.8.8")._endpoint_host(), "play.example")

    def test_flag_off_always_returns_public_host(self):
        # Behind container/k8s NAT every client looks private and sockname is internal.
        with mock.patch.object(config, "PUBLIC_HOST", "play.example"), \
             mock.patch.object(config, "ENDPOINT_FROM_DIALED_ADDR", False):
            self.assertEqual(_handler("172.17.0.1")._endpoint_host(), "play.example")


class EndpointFlagParsingTests(unittest.TestCase):
    def _flag(self, value):
        env = {k: v for k, v in os.environ.items() if k != "SPIRIT_ENDPOINT_FROM_DIALED_ADDR"}
        if value is not None:
            env["SPIRIT_ENDPOINT_FROM_DIALED_ADDR"] = value
        try:
            with mock.patch.dict(os.environ, env, clear=True):
                return importlib.reload(config).ENDPOINT_FROM_DIALED_ADDR
        finally:
            importlib.reload(config)

    def test_unset_defaults_on(self):
        self.assertTrue(self._flag(None))

    def test_off_spellings(self):
        for v in ("0", "false", "False", " no ", "OFF"):
            with self.subTest(v=v):
                self.assertFalse(self._flag(v))

    def test_on_spellings(self):
        for v in ("1", "true", "yes", "on"):
            with self.subTest(v=v):
                self.assertTrue(self._flag(v))


if __name__ == "__main__":
    unittest.main()
