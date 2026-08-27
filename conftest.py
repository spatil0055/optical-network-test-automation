import pytest
from framework.network_utils import load_config
from framework.ssh_client import SSHClient
from framework.optical_mock import MockOpticalTransceiver

@pytest.fixture(scope="session")
def config(): return load_config()

@pytest.fixture(scope="session")
def optical_device():
    # Replace with the real DUT/instrument adapter for hardware testing.
    return MockOpticalTransceiver()

@pytest.fixture(scope="session")
def dut_ssh(config):
    d = config["dut"]
    c = SSHClient(d["host"], d["username"], d["password"], d["ssh_port"])
    try: c.connect()
    except Exception as exc: pytest.skip(f"DUT SSH unavailable: {exc}")
    yield c
    c.close()
