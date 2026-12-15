import subprocess
import unittest
from unittest.mock import patch
from scripts.ios_simulator_smoke import wait_for_boot

class BootGate(unittest.TestCase):
    def test_normal_boot(self):
        with patch("scripts.ios_simulator_smoke.run",return_value="") as run:
            wait_for_boot("test")
            run.assert_called_once_with("xcrun","simctl","bootstatus","test","-b",timeout=210)
    def test_known_migration_only(self):
        timeout=subprocess.TimeoutExpired("bootstatus",210,output=b"Waiting on Data Migration")
        catalog='{"devices":{"runtime":[{"udid":"test","state":"Booted"}]}}'
        with patch("scripts.ios_simulator_smoke.run",side_effect=[timeout,catalog]):
            wait_for_boot("test")
        with patch("scripts.ios_simulator_smoke.run",side_effect=[timeout,catalog.replace("Booted","Shutdown")]):
            with self.assertRaises(subprocess.TimeoutExpired):wait_for_boot("test")
        unrelated=subprocess.TimeoutExpired("bootstatus",210,output=b"Other error")
        with patch("scripts.ios_simulator_smoke.run",side_effect=[unrelated,catalog]):
            with self.assertRaises(subprocess.TimeoutExpired):wait_for_boot("test")
if __name__=="__main__":unittest.main()
