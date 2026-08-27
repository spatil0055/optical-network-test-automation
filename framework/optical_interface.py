from abc import ABC,abstractmethod
class OpticalTransceiver(ABC):
    @abstractmethod
    def get_telemetry(self): raise NotImplementedError
    @abstractmethod
    def run_ber_test(self,pattern,duration_seconds): raise NotImplementedError
    @abstractmethod
    def get_fiber_link_state(self): raise NotImplementedError
