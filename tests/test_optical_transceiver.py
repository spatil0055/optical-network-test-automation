import pytest
from framework.assertions import assert_in_range
@pytest.mark.optical
@pytest.mark.transceiver
def test_wavelength(config,optical_device):
    t=optical_device.get_telemetry(); e=config['optical']['expected_wavelength_nm']; tol=config['optical']['wavelength_tolerance_nm']; assert_in_range(t.wavelength_nm,e-tol,e+tol,'wavelength_nm')
@pytest.mark.optical
def test_tx_power(config,optical_device):
    t=optical_device.get_telemetry(); l=config['optical']['tx_power_dbm']; assert_in_range(t.tx_power_dbm,l['min'],l['max'],'Tx power dBm')
@pytest.mark.optical
def test_rx_power(config,optical_device):
    t=optical_device.get_telemetry(); l=config['optical']['rx_power_dbm']; assert_in_range(t.rx_power_dbm,l['min'],l['max'],'Rx power dBm')
@pytest.mark.optical
def test_temperature_voltage(config,optical_device):
    t=optical_device.get_telemetry(); a=config['optical']['temperature_c']; b=config['optical']['voltage_v']; assert_in_range(t.temperature_c,a['min'],a['max'],'temperature'); assert_in_range(t.voltage_v,b['min'],b['max'],'voltage')
@pytest.mark.optical
def test_laser_rx_and_link(optical_device):
    t=optical_device.get_telemetry(); assert t.laser_enabled and t.rx_signal_present and t.link_up
