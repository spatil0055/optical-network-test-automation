import pytest
@pytest.mark.optical
def test_fiber_link_up(optical_device): assert optical_device.get_fiber_link_state()
