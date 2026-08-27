from framework.optical_models import OpticalTelemetry,BERResult
from framework.optical_interface import OpticalTransceiver
class MockOpticalTransceiver(OpticalTransceiver):
    def get_telemetry(self): return OpticalTelemetry(1310.2,1.1,-4.2,42.5,3.3,True,True,True)
    def run_ber_test(self,pattern="PRBS31",duration_seconds=10): return BERResult(pattern,0,10_000_000_000,0.0,duration_seconds)
    def get_fiber_link_state(self): return True
