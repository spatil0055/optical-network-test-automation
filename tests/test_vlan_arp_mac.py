import pytest,re
@pytest.mark.vlan
def test_vlan_configuration(dut_ssh,config):
    out,err=dut_ssh.execute('ip -d link show'); assert not err
    for v in config['vlan']['vlan_ids']: assert f'id {v}' in out
@pytest.mark.arp
def test_arp_table(dut_ssh,config):
    out,err=dut_ssh.execute('ip neigh'); assert not err; assert config['network']['server_ip'] in out
@pytest.mark.mac
def test_mac_learning(dut_ssh):
    out,err=dut_ssh.execute('ip neigh'); assert not err; assert re.search(r'([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}',out)
