# Real optical instrument adapters

Replace the mock optical backend with adapters for actual lab equipment.
Possible interfaces include SCPI/VISA, REST, SSH/CLI, SNMP, I2C/EEPROM, vendor SDKs, BERT APIs, optical power meters and oscilloscopes.

Recommended real adapters:
- optical_power_meter.py
- bert.py
- oscilloscope.py
- transceiver_api.py

Keep vendor-specific commands inside adapters and return normalized measurements to PyTest.
