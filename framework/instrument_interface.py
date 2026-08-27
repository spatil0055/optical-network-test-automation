from abc import ABC,abstractmethod
class OpticalInstrument(ABC):
    @abstractmethod
    def connect(self): raise NotImplementedError
    @abstractmethod
    def measure(self): raise NotImplementedError
    @abstractmethod
    def close(self): raise NotImplementedError
