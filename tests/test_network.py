import pytest
from framework.network_utils import ping_host,check_tcp_port
from framework.traffic_generator import UDPClient
@pytest.mark.network
def test_dut_ping(config): assert ping_host(config['network']['dut_ip'],4)
@pytest.mark.network
@pytest.mark.parametrize('port',[22,80,443])
def test_tcp_port(config,port): assert check_tcp_port(config['tcp']['host'],port)['success']
@pytest.mark.network
def test_udp_transmission(config): assert UDPClient(config['udp']['host'],config['udp']['port']).send(b'LUMILENS_TEST')['success']
