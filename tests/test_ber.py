import pytest
from framework.ber_analyzer import BERAnalyzer
@pytest.mark.optical
@pytest.mark.ber
def test_prbs31_ber(config,optical_device):
    r=optical_device.run_ber_test('PRBS31',10); assert r.total_bits>0; assert BERAnalyzer.calculate(r.bit_errors,r.total_bits)==r.ber; assert BERAnalyzer.validate(r,config['optical']['ber']['max'])
