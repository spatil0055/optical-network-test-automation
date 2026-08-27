from dataclasses import dataclass
@dataclass
class OpticalTelemetry:
    wavelength_nm: float; tx_power_dbm: float; rx_power_dbm: float; temperature_c: float; voltage_v: float; laser_enabled: bool; rx_signal_present: bool; link_up: bool
@dataclass
class BERResult:
    pattern: str; bit_errors: int; total_bits: int; ber: float; duration_seconds: float
