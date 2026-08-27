import pytest
from framework.network_utils import ping_statistics
@pytest.mark.performance
def test_packet_loss_and_latency(config):
    s=ping_statistics(config['network']['dut_ip'],config['performance']['ping_count'])
    assert s['reachable']
    assert s['loss_percent'] is not None and s['loss_percent']<=config['performance']['max_packet_loss_percent']
    if s['avg_latency_ms'] is not None: assert s['avg_latency_ms']<=config['performance']['max_latency_ms']
