# Rigol MHO / DHO5000 programming guide — settings

Parsed from the programming guide (889 settings). In scripts: `scpi_reference("rigol_mho5104")`; the driver uses them through `RigolMHO5104.GUIDE_OPTIONS`.

| Group | Setting | Query | Set | Values | Notes |
|---|---|---|---|---|---|
| Autoset | Peak | `:AUToset:PEAK?` | `:AUToset:PEAK {v}` |  | Sets or queries whether the peak-peak priority setting is enabled. (guide p. 42) |
| Autoset | Opench | `:AUToset:OPENch?` | `:AUToset:OPENch {v}` |  | Sets or queries whether to only test the enabled channel when performing the AUTO operation. (guide p. 42) |
| Autoset | Overlap | `:AUToset:OVERlap?` | `:AUToset:OVERlap {v}` |  | Sets or queries whether to enable the waveform display mode. (guide p. 43) |
| Autoset | Keepcoup | `:AUToset:KEEPcoup?` | `:AUToset:KEEPcoup {v}` |  | Sets or queries whether to enable keeping coupling. (guide p. 44) |
| Autoset | Lock | `:AUToset:LOCK?` | `:AUToset:LOCK {v}` |  | Sets or queries the on/off status of the AUTO function. (guide p. 44) |
| Autoset | Enable | `:AUToset:ENAble?` | `:AUToset:ENAble {v}` |  | Sets or queries whether to enable the AUTO function. (guide p. 45) |
| Acquire | Averages | `:ACQuire:AVERages?` | `:ACQuire:AVERages {v}` |  | Sets or queries the number of averages in the average acquisition mode. (guide p. 46) |
| Acquire | Bits | `:ACQuire:BITS?` | `:ACQuire:BITS {v}` | 14, 16 | Sets or queries the resolution bits supported by the oscilloscope in high-resolution mode. (guide p. 47) |
| Acquire | Mdepth | `:ACQuire:MDEPth?` | `:ACQuire:MDEPth {v}` | AUTO, 1k, 10k, 100k, 1M, 10M, 25M, 50M, 100M, 125M, 200M, 250M, 500M, 1000, 10000, 100000, 1000000, 10000000, 2500000… | Sets or queries the memory depth of the oscilloscope (that is, the number of waveform points that can be stored through the sampling in a si |
| Acquire | Type | `:ACQuire:TYPE?` | `:ACQuire:TYPE {v}` | NORMal, PEAK, AVERages, HRESolution | Sets or queries the acquisition mode of the oscilloscope. (guide p. 49) |
| Bus 1 | Mode | `:BUS1:MODE?` | `:BUS1:MODE {v}` | PARallel, RS232, SPI, IIC, LIN, CAN, IIS, FLEXray, M1553 | Sets or queries the decoding type of the specified decoding bus. (guide p. 51) |
| Bus 2 | Mode | `:BUS2:MODE?` | `:BUS2:MODE {v}` | PARallel, RS232, SPI, IIC, LIN, CAN, IIS, FLEXray, M1553 | Sets or queries the decoding type of the specified decoding bus. (guide p. 51) |
| Bus 3 | Mode | `:BUS3:MODE?` | `:BUS3:MODE {v}` | PARallel, RS232, SPI, IIC, LIN, CAN, IIS, FLEXray, M1553 | Sets or queries the decoding type of the specified decoding bus. (guide p. 51) |
| Bus 4 | Mode | `:BUS4:MODE?` | `:BUS4:MODE {v}` | PARallel, RS232, SPI, IIC, LIN, CAN, IIS, FLEXray, M1553 | Sets or queries the decoding type of the specified decoding bus. (guide p. 51) |
| Bus 1 | Display | `:BUS1:DISPlay?` | `:BUS1:DISPlay {v}` |  | Enables or disables the specified decoding bus; or queries the on/off display status of the specified decoding bus. (guide p. 52) |
| Bus 2 | Display | `:BUS2:DISPlay?` | `:BUS2:DISPlay {v}` |  | Enables or disables the specified decoding bus; or queries the on/off display status of the specified decoding bus. (guide p. 52) |
| Bus 3 | Display | `:BUS3:DISPlay?` | `:BUS3:DISPlay {v}` |  | Enables or disables the specified decoding bus; or queries the on/off display status of the specified decoding bus. (guide p. 52) |
| Bus 4 | Display | `:BUS4:DISPlay?` | `:BUS4:DISPlay {v}` |  | Enables or disables the specified decoding bus; or queries the on/off display status of the specified decoding bus. (guide p. 52) |
| Bus 1 | Event | `:BUS1:EVENt?` | `:BUS1:EVENt {v}` |  | Enables or disables the event table of the specified decoding bus; or queries the on/off status of the specified decoding bus event table. ( |
| Bus 2 | Event | `:BUS2:EVENt?` | `:BUS2:EVENt {v}` |  | Enables or disables the event table of the specified decoding bus; or queries the on/off status of the specified decoding bus event table. ( |
| Bus 3 | Event | `:BUS3:EVENt?` | `:BUS3:EVENt {v}` |  | Enables or disables the event table of the specified decoding bus; or queries the on/off status of the specified decoding bus event table. ( |
| Bus 4 | Event | `:BUS4:EVENt?` | `:BUS4:EVENt {v}` |  | Enables or disables the event table of the specified decoding bus; or queries the on/off status of the specified decoding bus event table. ( |
| Bus 1 | Label | `:BUS1:LABel?` | `:BUS1:LABel {v}` |  | Enables or disables the label of the specified decoding bus; or queries the on/off display status of the label of the specified decoding bus |
| Bus 2 | Label | `:BUS2:LABel?` | `:BUS2:LABel {v}` |  | Enables or disables the label of the specified decoding bus; or queries the on/off display status of the label of the specified decoding bus |
| Bus 3 | Label | `:BUS3:LABel?` | `:BUS3:LABel {v}` |  | Enables or disables the label of the specified decoding bus; or queries the on/off display status of the label of the specified decoding bus |
| Bus 4 | Label | `:BUS4:LABel?` | `:BUS4:LABel {v}` |  | Enables or disables the label of the specified decoding bus; or queries the on/off display status of the label of the specified decoding bus |
| Bus 1 | Position | `:BUS1:POSition?` | `:BUS1:POSition {v}` |  | Sets or queries the vertical position of the bus on the screen. (guide p. 56) |
| Bus 2 | Position | `:BUS2:POSition?` | `:BUS2:POSition {v}` |  | Sets or queries the vertical position of the bus on the screen. (guide p. 56) |
| Bus 3 | Position | `:BUS3:POSition?` | `:BUS3:POSition {v}` |  | Sets or queries the vertical position of the bus on the screen. (guide p. 56) |
| Bus 4 | Position | `:BUS4:POSition?` | `:BUS4:POSition {v}` |  | Sets or queries the vertical position of the bus on the screen. (guide p. 56) |
| Bus 1 · Parallel | Bus | `:BUS1:PARallel:BUS?` | `:BUS1:PARallel:BUS {v}` | D7D0, D15D8, D15D0, D0D7, D8D15, D0D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, USER | Sets or queries the source of Parallel decoding on the specific bus. (guide p. 59) |
| Bus 2 · Parallel | Bus | `:BUS2:PARallel:BUS?` | `:BUS2:PARallel:BUS {v}` | D7D0, D15D8, D15D0, D0D7, D8D15, D0D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, USER | Sets or queries the source of Parallel decoding on the specific bus. (guide p. 59) |
| Bus 3 · Parallel | Bus | `:BUS3:PARallel:BUS?` | `:BUS3:PARallel:BUS {v}` | D7D0, D15D8, D15D0, D0D7, D8D15, D0D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, USER | Sets or queries the source of Parallel decoding on the specific bus. (guide p. 59) |
| Bus 4 · Parallel | Bus | `:BUS4:PARallel:BUS?` | `:BUS4:PARallel:BUS {v}` | D7D0, D15D8, D15D0, D0D7, D8D15, D0D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, USER | Sets or queries the source of Parallel decoding on the specific bus. (guide p. 59) |
| Bus 1 · Parallel | Clk | `:BUS1:PARallel:CLK?` | `:BUS1:PARallel:CLK {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the clock source of Parallel decoding on the specified bus. (guide p. 60) |
| Bus 2 · Parallel | Clk | `:BUS2:PARallel:CLK?` | `:BUS2:PARallel:CLK {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the clock source of Parallel decoding on the specified bus. (guide p. 60) |
| Bus 3 · Parallel | Clk | `:BUS3:PARallel:CLK?` | `:BUS3:PARallel:CLK {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the clock source of Parallel decoding on the specified bus. (guide p. 60) |
| Bus 4 · Parallel | Clk | `:BUS4:PARallel:CLK?` | `:BUS4:PARallel:CLK {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the clock source of Parallel decoding on the specified bus. (guide p. 60) |
| Bus 1 · Parallel | Slope | `:BUS1:PARallel:SLOPe?` | `:BUS1:PARallel:SLOPe {v}` | POSitive, NEGative, BOTH | Sets or queries the edge type of the clock channel when being sampled by Parallel decoding on the data channel. (guide p. 61) |
| Bus 2 · Parallel | Slope | `:BUS2:PARallel:SLOPe?` | `:BUS2:PARallel:SLOPe {v}` | POSitive, NEGative, BOTH | Sets or queries the edge type of the clock channel when being sampled by Parallel decoding on the data channel. (guide p. 61) |
| Bus 3 · Parallel | Slope | `:BUS3:PARallel:SLOPe?` | `:BUS3:PARallel:SLOPe {v}` | POSitive, NEGative, BOTH | Sets or queries the edge type of the clock channel when being sampled by Parallel decoding on the data channel. (guide p. 61) |
| Bus 4 · Parallel | Slope | `:BUS4:PARallel:SLOPe?` | `:BUS4:PARallel:SLOPe {v}` | POSitive, NEGative, BOTH | Sets or queries the edge type of the clock channel when being sampled by Parallel decoding on the data channel. (guide p. 61) |
| Bus 1 · Parallel | Width | `:BUS1:PARallel:WIDTh?` | `:BUS1:PARallel:WIDTh {v}` |  | Sets or queries the data width (number of bits per frame) of Parallel decoding on the specified bus. (guide p. 61) |
| Bus 2 · Parallel | Width | `:BUS2:PARallel:WIDTh?` | `:BUS2:PARallel:WIDTh {v}` |  | Sets or queries the data width (number of bits per frame) of Parallel decoding on the specified bus. (guide p. 61) |
| Bus 3 · Parallel | Width | `:BUS3:PARallel:WIDTh?` | `:BUS3:PARallel:WIDTh {v}` |  | Sets or queries the data width (number of bits per frame) of Parallel decoding on the specified bus. (guide p. 61) |
| Bus 4 · Parallel | Width | `:BUS4:PARallel:WIDTh?` | `:BUS4:PARallel:WIDTh {v}` |  | Sets or queries the data width (number of bits per frame) of Parallel decoding on the specified bus. (guide p. 61) |
| Bus 1 · Parallel | Bitx | `:BUS1:PARallel:BITX?` | `:BUS1:PARallel:BITX {v}` |  | Sets or queries the data bit that the parallel bus requires to set for the channel source. (guide p. 62) |
| Bus 2 · Parallel | Bitx | `:BUS2:PARallel:BITX?` | `:BUS2:PARallel:BITX {v}` |  | Sets or queries the data bit that the parallel bus requires to set for the channel source. (guide p. 62) |
| Bus 3 · Parallel | Bitx | `:BUS3:PARallel:BITX?` | `:BUS3:PARallel:BITX {v}` |  | Sets or queries the data bit that the parallel bus requires to set for the channel source. (guide p. 62) |
| Bus 4 · Parallel | Bitx | `:BUS4:PARallel:BITX?` | `:BUS4:PARallel:BITX {v}` |  | Sets or queries the data bit that the parallel bus requires to set for the channel source. (guide p. 62) |
| Bus 1 · Parallel | Source | `:BUS1:PARallel:SOURce?` | `:BUS1:PARallel:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the currently selected data bit. (guide p. 63) |
| Bus 2 · Parallel | Source | `:BUS2:PARallel:SOURce?` | `:BUS2:PARallel:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the currently selected data bit. (guide p. 63) |
| Bus 3 · Parallel | Source | `:BUS3:PARallel:SOURce?` | `:BUS3:PARallel:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the currently selected data bit. (guide p. 63) |
| Bus 4 · Parallel | Source | `:BUS4:PARallel:SOURce?` | `:BUS4:PARallel:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the currently selected data bit. (guide p. 63) |
| Bus 1 · Parallel | Endian | `:BUS1:PARallel:ENDian?` | `:BUS1:PARallel:ENDian {v}` | MSB, LSB | Sets or queries the endian of Parallel decoding on the specified decoding bus. (guide p. 64) |
| Bus 2 · Parallel | Endian | `:BUS2:PARallel:ENDian?` | `:BUS2:PARallel:ENDian {v}` | MSB, LSB | Sets or queries the endian of Parallel decoding on the specified decoding bus. (guide p. 64) |
| Bus 3 · Parallel | Endian | `:BUS3:PARallel:ENDian?` | `:BUS3:PARallel:ENDian {v}` | MSB, LSB | Sets or queries the endian of Parallel decoding on the specified decoding bus. (guide p. 64) |
| Bus 4 · Parallel | Endian | `:BUS4:PARallel:ENDian?` | `:BUS4:PARallel:ENDian {v}` | MSB, LSB | Sets or queries the endian of Parallel decoding on the specified decoding bus. (guide p. 64) |
| Bus 1 · Parallel | Polarity | `:BUS1:PARallel:POLarity?` | `:BUS1:PARallel:POLarity {v}` | NEGative, POSitive | Sets or queries the data polarity of Parallel decoding. (guide p. 65) |
| Bus 2 · Parallel | Polarity | `:BUS2:PARallel:POLarity?` | `:BUS2:PARallel:POLarity {v}` | NEGative, POSitive | Sets or queries the data polarity of Parallel decoding. (guide p. 65) |
| Bus 3 · Parallel | Polarity | `:BUS3:PARallel:POLarity?` | `:BUS3:PARallel:POLarity {v}` | NEGative, POSitive | Sets or queries the data polarity of Parallel decoding. (guide p. 65) |
| Bus 4 · Parallel | Polarity | `:BUS4:PARallel:POLarity?` | `:BUS4:PARallel:POLarity {v}` | NEGative, POSitive | Sets or queries the data polarity of Parallel decoding. (guide p. 65) |
| Bus 1 · RS232 | Polarity | `:BUS1:RS232:POLarity?` | `:BUS1:RS232:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of RS232 decoding on the specified bus. (guide p. 68) |
| Bus 2 · RS232 | Polarity | `:BUS2:RS232:POLarity?` | `:BUS2:RS232:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of RS232 decoding on the specified bus. (guide p. 68) |
| Bus 3 · RS232 | Polarity | `:BUS3:RS232:POLarity?` | `:BUS3:RS232:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of RS232 decoding on the specified bus. (guide p. 68) |
| Bus 4 · RS232 | Polarity | `:BUS4:RS232:POLarity?` | `:BUS4:RS232:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of RS232 decoding on the specified bus. (guide p. 68) |
| Bus 1 · RS232 | Parity | `:BUS1:RS232:PARity?` | `:BUS1:RS232:PARity {v}` | NONE, ODD, EVEN | Sets or queries the odd-even check mode of data transmission in RS232 decoding. (guide p. 69) |
| Bus 2 · RS232 | Parity | `:BUS2:RS232:PARity?` | `:BUS2:RS232:PARity {v}` | NONE, ODD, EVEN | Sets or queries the odd-even check mode of data transmission in RS232 decoding. (guide p. 69) |
| Bus 3 · RS232 | Parity | `:BUS3:RS232:PARity?` | `:BUS3:RS232:PARity {v}` | NONE, ODD, EVEN | Sets or queries the odd-even check mode of data transmission in RS232 decoding. (guide p. 69) |
| Bus 4 · RS232 | Parity | `:BUS4:RS232:PARity?` | `:BUS4:RS232:PARity {v}` | NONE, ODD, EVEN | Sets or queries the odd-even check mode of data transmission in RS232 decoding. (guide p. 69) |
| Bus 1 · RS232 | Endian | `:BUS1:RS232:ENDian?` | `:BUS1:RS232:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in RS232 decoding. (guide p. 70) |
| Bus 2 · RS232 | Endian | `:BUS2:RS232:ENDian?` | `:BUS2:RS232:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in RS232 decoding. (guide p. 70) |
| Bus 3 · RS232 | Endian | `:BUS3:RS232:ENDian?` | `:BUS3:RS232:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in RS232 decoding. (guide p. 70) |
| Bus 4 · RS232 | Endian | `:BUS4:RS232:ENDian?` | `:BUS4:RS232:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in RS232 decoding. (guide p. 70) |
| Bus 1 · RS232 | Baud | `:BUS1:RS232:BAUD?` | `:BUS1:RS232:BAUD {v}` |  | Sets or queries the baud rate of data transmission in RS232 decoding. The default unit is bps. (guide p. 70) |
| Bus 2 · RS232 | Baud | `:BUS2:RS232:BAUD?` | `:BUS2:RS232:BAUD {v}` |  | Sets or queries the baud rate of data transmission in RS232 decoding. The default unit is bps. (guide p. 70) |
| Bus 3 · RS232 | Baud | `:BUS3:RS232:BAUD?` | `:BUS3:RS232:BAUD {v}` |  | Sets or queries the baud rate of data transmission in RS232 decoding. The default unit is bps. (guide p. 70) |
| Bus 4 · RS232 | Baud | `:BUS4:RS232:BAUD?` | `:BUS4:RS232:BAUD {v}` |  | Sets or queries the baud rate of data transmission in RS232 decoding. The default unit is bps. (guide p. 70) |
| Bus 1 · RS232 | Dbits | `:BUS1:RS232:DBITs?` | `:BUS1:RS232:DBITs {v}` | 5, 6, 7, 8, 9 | Sets or queries the data width of RS232 decoding. (guide p. 71) |
| Bus 2 · RS232 | Dbits | `:BUS2:RS232:DBITs?` | `:BUS2:RS232:DBITs {v}` | 5, 6, 7, 8, 9 | Sets or queries the data width of RS232 decoding. (guide p. 71) |
| Bus 3 · RS232 | Dbits | `:BUS3:RS232:DBITs?` | `:BUS3:RS232:DBITs {v}` | 5, 6, 7, 8, 9 | Sets or queries the data width of RS232 decoding. (guide p. 71) |
| Bus 4 · RS232 | Dbits | `:BUS4:RS232:DBITs?` | `:BUS4:RS232:DBITs {v}` | 5, 6, 7, 8, 9 | Sets or queries the data width of RS232 decoding. (guide p. 71) |
| Bus 1 · RS232 | Sbits | `:BUS1:RS232:SBITs?` | `:BUS1:RS232:SBITs {v}` | 1, 1.5, 2 | Sets or queries the stop bits of each frame of data in RS232 decoding. (guide p. 72) |
| Bus 2 · RS232 | Sbits | `:BUS2:RS232:SBITs?` | `:BUS2:RS232:SBITs {v}` | 1, 1.5, 2 | Sets or queries the stop bits of each frame of data in RS232 decoding. (guide p. 72) |
| Bus 3 · RS232 | Sbits | `:BUS3:RS232:SBITs?` | `:BUS3:RS232:SBITs {v}` | 1, 1.5, 2 | Sets or queries the stop bits of each frame of data in RS232 decoding. (guide p. 72) |
| Bus 4 · RS232 | Sbits | `:BUS4:RS232:SBITs?` | `:BUS4:RS232:SBITs {v}` | 1, 1.5, 2 | Sets or queries the stop bits of each frame of data in RS232 decoding. (guide p. 72) |
| Bus 1 · IIC · Sclk | Source | `:BUS1:IIC:SCLK:SOURce?` | `:BUS1:IIC:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of I2C decoding. (guide p. 73) |
| Bus 2 · IIC · Sclk | Source | `:BUS2:IIC:SCLK:SOURce?` | `:BUS2:IIC:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of I2C decoding. (guide p. 73) |
| Bus 3 · IIC · Sclk | Source | `:BUS3:IIC:SCLK:SOURce?` | `:BUS3:IIC:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of I2C decoding. (guide p. 73) |
| Bus 4 · IIC · Sclk | Source | `:BUS4:IIC:SCLK:SOURce?` | `:BUS4:IIC:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of I2C decoding. (guide p. 73) |
| Bus 1 · IIC · Sda | Source | `:BUS1:IIC:SDA:SOURce?` | `:BUS1:IIC:SDA:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2C decoding on the specified bus. (guide p. 73) |
| Bus 2 · IIC · Sda | Source | `:BUS2:IIC:SDA:SOURce?` | `:BUS2:IIC:SDA:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2C decoding on the specified bus. (guide p. 73) |
| Bus 3 · IIC · Sda | Source | `:BUS3:IIC:SDA:SOURce?` | `:BUS3:IIC:SDA:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2C decoding on the specified bus. (guide p. 73) |
| Bus 4 · IIC · Sda | Source | `:BUS4:IIC:SDA:SOURce?` | `:BUS4:IIC:SDA:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2C decoding on the specified bus. (guide p. 73) |
| Bus 1 · IIC | Exchange | `:BUS1:IIC:EXCHange?` | `:BUS1:IIC:EXCHange {v}` |  | Sets to exchange the clock channel source and the data channel source of I2C decoding on the specified bus; queries whether the clock channe |
| Bus 2 · IIC | Exchange | `:BUS2:IIC:EXCHange?` | `:BUS2:IIC:EXCHange {v}` |  | Sets to exchange the clock channel source and the data channel source of I2C decoding on the specified bus; queries whether the clock channe |
| Bus 3 · IIC | Exchange | `:BUS3:IIC:EXCHange?` | `:BUS3:IIC:EXCHange {v}` |  | Sets to exchange the clock channel source and the data channel source of I2C decoding on the specified bus; queries whether the clock channe |
| Bus 4 · IIC | Exchange | `:BUS4:IIC:EXCHange?` | `:BUS4:IIC:EXCHange {v}` |  | Sets to exchange the clock channel source and the data channel source of I2C decoding on the specified bus; queries whether the clock channe |
| Bus 1 · IIC | Address | `:BUS1:IIC:ADDRess?` | `:BUS1:IIC:ADDRess {v}` | NORMal, RW | Sets or queries the address mode of I2C decoding. (guide p. 75) |
| Bus 2 · IIC | Address | `:BUS2:IIC:ADDRess?` | `:BUS2:IIC:ADDRess {v}` | NORMal, RW | Sets or queries the address mode of I2C decoding. (guide p. 75) |
| Bus 3 · IIC | Address | `:BUS3:IIC:ADDRess?` | `:BUS3:IIC:ADDRess {v}` | NORMal, RW | Sets or queries the address mode of I2C decoding. (guide p. 75) |
| Bus 4 · IIC | Address | `:BUS4:IIC:ADDRess?` | `:BUS4:IIC:ADDRess {v}` | NORMal, RW | Sets or queries the address mode of I2C decoding. (guide p. 75) |
| Bus 1 · IIC | Addbits | `:BUS1:IIC:ADDBits?` | `:BUS1:IIC:ADDBits {v}` | 7, 8, 10 | Sets or queries the address width of I2C decoding on the specified bus. (guide p. 76) |
| Bus 2 · IIC | Addbits | `:BUS2:IIC:ADDBits?` | `:BUS2:IIC:ADDBits {v}` | 7, 8, 10 | Sets or queries the address width of I2C decoding on the specified bus. (guide p. 76) |
| Bus 3 · IIC | Addbits | `:BUS3:IIC:ADDBits?` | `:BUS3:IIC:ADDBits {v}` | 7, 8, 10 | Sets or queries the address width of I2C decoding on the specified bus. (guide p. 76) |
| Bus 4 · IIC | Addbits | `:BUS4:IIC:ADDBits?` | `:BUS4:IIC:ADDBits {v}` | 7, 8, 10 | Sets or queries the address width of I2C decoding on the specified bus. (guide p. 76) |
| Bus 1 · SPI · Sclk | Source | `:BUS1:SPI:SCLK:SOURce?` | `:BUS1:SPI:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of SPI decoding on the specified bus. (guide p. 77) |
| Bus 2 · SPI · Sclk | Source | `:BUS2:SPI:SCLK:SOURce?` | `:BUS2:SPI:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of SPI decoding on the specified bus. (guide p. 77) |
| Bus 3 · SPI · Sclk | Source | `:BUS3:SPI:SCLK:SOURce?` | `:BUS3:SPI:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of SPI decoding on the specified bus. (guide p. 77) |
| Bus 4 · SPI · Sclk | Source | `:BUS4:SPI:SCLK:SOURce?` | `:BUS4:SPI:SCLK:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of SPI decoding on the specified bus. (guide p. 77) |
| Bus 1 · SPI · Sclk | Slope | `:BUS1:SPI:SCLK:SLOPe?` | `:BUS1:SPI:SCLK:SLOPe {v}` | POSitive, NEGative | Sets or queries the clock edge type of the SPI decoding. (guide p. 78) |
| Bus 2 · SPI · Sclk | Slope | `:BUS2:SPI:SCLK:SLOPe?` | `:BUS2:SPI:SCLK:SLOPe {v}` | POSitive, NEGative | Sets or queries the clock edge type of the SPI decoding. (guide p. 78) |
| Bus 3 · SPI · Sclk | Slope | `:BUS3:SPI:SCLK:SLOPe?` | `:BUS3:SPI:SCLK:SLOPe {v}` | POSitive, NEGative | Sets or queries the clock edge type of the SPI decoding. (guide p. 78) |
| Bus 4 · SPI · Sclk | Slope | `:BUS4:SPI:SCLK:SLOPe?` | `:BUS4:SPI:SCLK:SLOPe {v}` | POSitive, NEGative | Sets or queries the clock edge type of the SPI decoding. (guide p. 78) |
| Bus 1 · SPI · Miso | Source | `:BUS1:SPI:MISO:SOURce?` | `:BUS1:SPI:MISO:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MISO data source of SPI decoding on the specified bus. (guide p. 79) |
| Bus 2 · SPI · Miso | Source | `:BUS2:SPI:MISO:SOURce?` | `:BUS2:SPI:MISO:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MISO data source of SPI decoding on the specified bus. (guide p. 79) |
| Bus 3 · SPI · Miso | Source | `:BUS3:SPI:MISO:SOURce?` | `:BUS3:SPI:MISO:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MISO data source of SPI decoding on the specified bus. (guide p. 79) |
| Bus 4 · SPI · Miso | Source | `:BUS4:SPI:MISO:SOURce?` | `:BUS4:SPI:MISO:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MISO data source of SPI decoding on the specified bus. (guide p. 79) |
| Bus 1 · SPI · Mosi | Source | `:BUS1:SPI:MOSI:SOURce?` | `:BUS1:SPI:MOSI:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MOSI data source of SPI decoding on the specified bus. (guide p. 80) |
| Bus 2 · SPI · Mosi | Source | `:BUS2:SPI:MOSI:SOURce?` | `:BUS2:SPI:MOSI:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MOSI data source of SPI decoding on the specified bus. (guide p. 80) |
| Bus 3 · SPI · Mosi | Source | `:BUS3:SPI:MOSI:SOURce?` | `:BUS3:SPI:MOSI:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MOSI data source of SPI decoding on the specified bus. (guide p. 80) |
| Bus 4 · SPI · Mosi | Source | `:BUS4:SPI:MOSI:SOURce?` | `:BUS4:SPI:MOSI:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets or queries the MOSI data source of SPI decoding on the specified bus. (guide p. 80) |
| Bus 1 · SPI | Polarity | `:BUS1:SPI:POLarity?` | `:BUS1:SPI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of the SPI decoding on the specified decoding bus. (guide p. 81) |
| Bus 2 · SPI | Polarity | `:BUS2:SPI:POLarity?` | `:BUS2:SPI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of the SPI decoding on the specified decoding bus. (guide p. 81) |
| Bus 3 · SPI | Polarity | `:BUS3:SPI:POLarity?` | `:BUS3:SPI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of the SPI decoding on the specified decoding bus. (guide p. 81) |
| Bus 4 · SPI | Polarity | `:BUS4:SPI:POLarity?` | `:BUS4:SPI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of the SPI decoding on the specified decoding bus. (guide p. 81) |
| Bus 1 · SPI · Miso | Polarity | `:BUS1:SPI:MISO:POLarity?` | `:BUS1:SPI:MISO:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MISO data line of SPI decoding. (guide p. 81) |
| Bus 2 · SPI · Miso | Polarity | `:BUS2:SPI:MISO:POLarity?` | `:BUS2:SPI:MISO:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MISO data line of SPI decoding. (guide p. 81) |
| Bus 3 · SPI · Miso | Polarity | `:BUS3:SPI:MISO:POLarity?` | `:BUS3:SPI:MISO:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MISO data line of SPI decoding. (guide p. 81) |
| Bus 4 · SPI · Miso | Polarity | `:BUS4:SPI:MISO:POLarity?` | `:BUS4:SPI:MISO:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MISO data line of SPI decoding. (guide p. 81) |
| Bus 1 · SPI · Mosi | Polarity | `:BUS1:SPI:MOSI:POLarity?` | `:BUS1:SPI:MOSI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MOSI data line of SPI decoding. (guide p. 82) |
| Bus 2 · SPI · Mosi | Polarity | `:BUS2:SPI:MOSI:POLarity?` | `:BUS2:SPI:MOSI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MOSI data line of SPI decoding. (guide p. 82) |
| Bus 3 · SPI · Mosi | Polarity | `:BUS3:SPI:MOSI:POLarity?` | `:BUS3:SPI:MOSI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MOSI data line of SPI decoding. (guide p. 82) |
| Bus 4 · SPI · Mosi | Polarity | `:BUS4:SPI:MOSI:POLarity?` | `:BUS4:SPI:MOSI:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of MOSI data line of SPI decoding. (guide p. 82) |
| Bus 1 · SPI | Dbits | `:BUS1:SPI:DBITs?` | `:BUS1:SPI:DBITs {v}` |  | Sets or queries the data width of SPI decoding. (guide p. 83) |
| Bus 2 · SPI | Dbits | `:BUS2:SPI:DBITs?` | `:BUS2:SPI:DBITs {v}` |  | Sets or queries the data width of SPI decoding. (guide p. 83) |
| Bus 3 · SPI | Dbits | `:BUS3:SPI:DBITs?` | `:BUS3:SPI:DBITs {v}` |  | Sets or queries the data width of SPI decoding. (guide p. 83) |
| Bus 4 · SPI | Dbits | `:BUS4:SPI:DBITs?` | `:BUS4:SPI:DBITs {v}` |  | Sets or queries the data width of SPI decoding. (guide p. 83) |
| Bus 1 · SPI | Endian | `:BUS1:SPI:ENDian?` | `:BUS1:SPI:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in SPI decoding. (guide p. 83) |
| Bus 2 · SPI | Endian | `:BUS2:SPI:ENDian?` | `:BUS2:SPI:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in SPI decoding. (guide p. 83) |
| Bus 3 · SPI | Endian | `:BUS3:SPI:ENDian?` | `:BUS3:SPI:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in SPI decoding. (guide p. 83) |
| Bus 4 · SPI | Endian | `:BUS4:SPI:ENDian?` | `:BUS4:SPI:ENDian {v}` | MSB, LSB | Sets or queries the endian of data transmission in SPI decoding. (guide p. 83) |
| Bus 1 · SPI | Mode | `:BUS1:SPI:MODE?` | `:BUS1:SPI:MODE {v}` | CS, TIMeout | Sets or queries the decode mode of SPI decoding. (guide p. 84) |
| Bus 2 · SPI | Mode | `:BUS2:SPI:MODE?` | `:BUS2:SPI:MODE {v}` | CS, TIMeout | Sets or queries the decode mode of SPI decoding. (guide p. 84) |
| Bus 3 · SPI | Mode | `:BUS3:SPI:MODE?` | `:BUS3:SPI:MODE {v}` | CS, TIMeout | Sets or queries the decode mode of SPI decoding. (guide p. 84) |
| Bus 4 · SPI | Mode | `:BUS4:SPI:MODE?` | `:BUS4:SPI:MODE {v}` | CS, TIMeout | Sets or queries the decode mode of SPI decoding. (guide p. 84) |
| Bus 1 · SPI · Timeout | Time | `:BUS1:SPI:TIMeout:TIME?` | `:BUS1:SPI:TIMeout:TIME {v}` |  | Sets or queries the timeout value of SPI decoding on the specified bus. The unit is s. (guide p. 85) |
| Bus 2 · SPI · Timeout | Time | `:BUS2:SPI:TIMeout:TIME?` | `:BUS2:SPI:TIMeout:TIME {v}` |  | Sets or queries the timeout value of SPI decoding on the specified bus. The unit is s. (guide p. 85) |
| Bus 3 · SPI · Timeout | Time | `:BUS3:SPI:TIMeout:TIME?` | `:BUS3:SPI:TIMeout:TIME {v}` |  | Sets or queries the timeout value of SPI decoding on the specified bus. The unit is s. (guide p. 85) |
| Bus 4 · SPI · Timeout | Time | `:BUS4:SPI:TIMeout:TIME?` | `:BUS4:SPI:TIMeout:TIME {v}` |  | Sets or queries the timeout value of SPI decoding on the specified bus. The unit is s. (guide p. 85) |
| Bus 1 · SPI · Ss | Source | `:BUS1:SPI:SS:SOURce?` | `:BUS1:SPI:SS:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the CS line of SPI decoding on the specified bus. (guide p. 86) |
| Bus 2 · SPI · Ss | Source | `:BUS2:SPI:SS:SOURce?` | `:BUS2:SPI:SS:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the CS line of SPI decoding on the specified bus. (guide p. 86) |
| Bus 3 · SPI · Ss | Source | `:BUS3:SPI:SS:SOURce?` | `:BUS3:SPI:SS:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the CS line of SPI decoding on the specified bus. (guide p. 86) |
| Bus 4 · SPI · Ss | Source | `:BUS4:SPI:SS:SOURce?` | `:BUS4:SPI:SS:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the CS line of SPI decoding on the specified bus. (guide p. 86) |
| Bus 1 · SPI · Ss | Polarity | `:BUS1:SPI:SS:POLarity?` | `:BUS1:SPI:SS:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of CS line of SPI decoding on the specified bus. (guide p. 87) |
| Bus 2 · SPI · Ss | Polarity | `:BUS2:SPI:SS:POLarity?` | `:BUS2:SPI:SS:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of CS line of SPI decoding on the specified bus. (guide p. 87) |
| Bus 3 · SPI · Ss | Polarity | `:BUS3:SPI:SS:POLarity?` | `:BUS3:SPI:SS:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of CS line of SPI decoding on the specified bus. (guide p. 87) |
| Bus 4 · SPI · Ss | Polarity | `:BUS4:SPI:SS:POLarity?` | `:BUS4:SPI:SS:POLarity {v}` | HIGH, LOW | Sets or queries the polarity of CS line of SPI decoding on the specified bus. (guide p. 87) |
| Bus 1 · CAN | Stype | `:BUS1:CAN:STYPe?` | `:BUS1:CAN:STYPe {v}` | TX, RX, CANH, CANL, DIFFerential | Sets or queries the signal type of CAN decoding. (guide p. 89) |
| Bus 2 · CAN | Stype | `:BUS2:CAN:STYPe?` | `:BUS2:CAN:STYPe {v}` | TX, RX, CANH, CANL, DIFFerential | Sets or queries the signal type of CAN decoding. (guide p. 89) |
| Bus 3 · CAN | Stype | `:BUS3:CAN:STYPe?` | `:BUS3:CAN:STYPe {v}` | TX, RX, CANH, CANL, DIFFerential | Sets or queries the signal type of CAN decoding. (guide p. 89) |
| Bus 4 · CAN | Stype | `:BUS4:CAN:STYPe?` | `:BUS4:CAN:STYPe {v}` | TX, RX, CANH, CANL, DIFFerential | Sets or queries the signal type of CAN decoding. (guide p. 89) |
| Bus 1 · CAN | Baud | `:BUS1:CAN:BAUD?` | `:BUS1:CAN:BAUD {v}` |  | Sets or queries the signal rate of CAN decoding on the specified decoding bus. The unit is bps. (guide p. 90) |
| Bus 2 · CAN | Baud | `:BUS2:CAN:BAUD?` | `:BUS2:CAN:BAUD {v}` |  | Sets or queries the signal rate of CAN decoding on the specified decoding bus. The unit is bps. (guide p. 90) |
| Bus 3 · CAN | Baud | `:BUS3:CAN:BAUD?` | `:BUS3:CAN:BAUD {v}` |  | Sets or queries the signal rate of CAN decoding on the specified decoding bus. The unit is bps. (guide p. 90) |
| Bus 4 · CAN | Baud | `:BUS4:CAN:BAUD?` | `:BUS4:CAN:BAUD {v}` |  | Sets or queries the signal rate of CAN decoding on the specified decoding bus. The unit is bps. (guide p. 90) |
| Bus 1 · CAN | Spoint | `:BUS1:CAN:SPOint?` | `:BUS1:CAN:SPOint {v}` |  | Sets or queries the sample point position of CAN decoding on the specified bus (expressed in %). (guide p. 91) |
| Bus 2 · CAN | Spoint | `:BUS2:CAN:SPOint?` | `:BUS2:CAN:SPOint {v}` |  | Sets or queries the sample point position of CAN decoding on the specified bus (expressed in %). (guide p. 91) |
| Bus 3 · CAN | Spoint | `:BUS3:CAN:SPOint?` | `:BUS3:CAN:SPOint {v}` |  | Sets or queries the sample point position of CAN decoding on the specified bus (expressed in %). (guide p. 91) |
| Bus 4 · CAN | Spoint | `:BUS4:CAN:SPOint?` | `:BUS4:CAN:SPOint {v}` |  | Sets or queries the sample point position of CAN decoding on the specified bus (expressed in %). (guide p. 91) |
| Bus 1 · CAN | Fdbaud | `:BUS1:CAN:FDBaud?` | `:BUS1:CAN:FDBaud {v}` |  | Sets or queries the signal rate of CAN-FD decoding on the specified decoding bus. The unit is bps. (guide p. 91) |
| Bus 2 · CAN | Fdbaud | `:BUS2:CAN:FDBaud?` | `:BUS2:CAN:FDBaud {v}` |  | Sets or queries the signal rate of CAN-FD decoding on the specified decoding bus. The unit is bps. (guide p. 91) |
| Bus 3 · CAN | Fdbaud | `:BUS3:CAN:FDBaud?` | `:BUS3:CAN:FDBaud {v}` |  | Sets or queries the signal rate of CAN-FD decoding on the specified decoding bus. The unit is bps. (guide p. 91) |
| Bus 4 · CAN | Fdbaud | `:BUS4:CAN:FDBaud?` | `:BUS4:CAN:FDBaud {v}` |  | Sets or queries the signal rate of CAN-FD decoding on the specified decoding bus. The unit is bps. (guide p. 91) |
| Bus 1 · CAN | Fdspoint | `:BUS1:CAN:FDSPoint?` | `:BUS1:CAN:FDSPoint {v}` |  | Sets or queries the sample point position of CAN-FD decoding on the specified bus (expressed in %). (guide p. 92) |
| Bus 2 · CAN | Fdspoint | `:BUS2:CAN:FDSPoint?` | `:BUS2:CAN:FDSPoint {v}` |  | Sets or queries the sample point position of CAN-FD decoding on the specified bus (expressed in %). (guide p. 92) |
| Bus 3 · CAN | Fdspoint | `:BUS3:CAN:FDSPoint?` | `:BUS3:CAN:FDSPoint {v}` |  | Sets or queries the sample point position of CAN-FD decoding on the specified bus (expressed in %). (guide p. 92) |
| Bus 4 · CAN | Fdspoint | `:BUS4:CAN:FDSPoint?` | `:BUS4:CAN:FDSPoint {v}` |  | Sets or queries the sample point position of CAN-FD decoding on the specified bus (expressed in %). (guide p. 92) |
| Bus 1 · Flexray | Baud | `:BUS1:FLEXray:BAUD?` | `:BUS1:FLEXray:BAUD {v}` | 2500000, 5000000, 10000000 | Sets or queries the signal rate of FlexRay decoding. The default unit is bps. (guide p. 93) |
| Bus 2 · Flexray | Baud | `:BUS2:FLEXray:BAUD?` | `:BUS2:FLEXray:BAUD {v}` | 2500000, 5000000, 10000000 | Sets or queries the signal rate of FlexRay decoding. The default unit is bps. (guide p. 93) |
| Bus 3 · Flexray | Baud | `:BUS3:FLEXray:BAUD?` | `:BUS3:FLEXray:BAUD {v}` | 2500000, 5000000, 10000000 | Sets or queries the signal rate of FlexRay decoding. The default unit is bps. (guide p. 93) |
| Bus 4 · Flexray | Baud | `:BUS4:FLEXray:BAUD?` | `:BUS4:FLEXray:BAUD {v}` | 2500000, 5000000, 10000000 | Sets or queries the signal rate of FlexRay decoding. The default unit is bps. (guide p. 93) |
| Bus 1 · Flexray | Source | `:BUS1:FLEXray:SOURce?` | `:BUS1:FLEXray:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of FlexRay decoding. (guide p. 93) |
| Bus 2 · Flexray | Source | `:BUS2:FLEXray:SOURce?` | `:BUS2:FLEXray:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of FlexRay decoding. (guide p. 93) |
| Bus 3 · Flexray | Source | `:BUS3:FLEXray:SOURce?` | `:BUS3:FLEXray:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of FlexRay decoding. (guide p. 93) |
| Bus 4 · Flexray | Source | `:BUS4:FLEXray:SOURce?` | `:BUS4:FLEXray:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of FlexRay decoding. (guide p. 93) |
| Bus 1 · Flexray | Spoint | `:BUS1:FLEXray:SPOint?` | `:BUS1:FLEXray:SPOint {v}` |  | Sets or queries the sample point position of FlexRay decoding on the specified bus (expressed in %). (guide p. 94) |
| Bus 2 · Flexray | Spoint | `:BUS2:FLEXray:SPOint?` | `:BUS2:FLEXray:SPOint {v}` |  | Sets or queries the sample point position of FlexRay decoding on the specified bus (expressed in %). (guide p. 94) |
| Bus 3 · Flexray | Spoint | `:BUS3:FLEXray:SPOint?` | `:BUS3:FLEXray:SPOint {v}` |  | Sets or queries the sample point position of FlexRay decoding on the specified bus (expressed in %). (guide p. 94) |
| Bus 4 · Flexray | Spoint | `:BUS4:FLEXray:SPOint?` | `:BUS4:FLEXray:SPOint {v}` |  | Sets or queries the sample point position of FlexRay decoding on the specified bus (expressed in %). (guide p. 94) |
| Bus 1 · Flexray | Stype | `:BUS1:FLEXray:STYPe?` | `:BUS1:FLEXray:STYPe {v}` | BP, BM, RT | Sets or queries the signal type of FlexRay decoding on the specified bus. (guide p. 95) |
| Bus 2 · Flexray | Stype | `:BUS2:FLEXray:STYPe?` | `:BUS2:FLEXray:STYPe {v}` | BP, BM, RT | Sets or queries the signal type of FlexRay decoding on the specified bus. (guide p. 95) |
| Bus 3 · Flexray | Stype | `:BUS3:FLEXray:STYPe?` | `:BUS3:FLEXray:STYPe {v}` | BP, BM, RT | Sets or queries the signal type of FlexRay decoding on the specified bus. (guide p. 95) |
| Bus 4 · Flexray | Stype | `:BUS4:FLEXray:STYPe?` | `:BUS4:FLEXray:STYPe {v}` | BP, BM, RT | Sets or queries the signal type of FlexRay decoding on the specified bus. (guide p. 95) |
| Bus 1 · Flexray | Channel | `:BUS1:FLEXray:CHANnel?` | `:BUS1:FLEXray:CHANnel {v}` | A, B | Sets or queries the selected source channel of FlexRay decoding on the specified bus. (guide p. 96) |
| Bus 2 · Flexray | Channel | `:BUS2:FLEXray:CHANnel?` | `:BUS2:FLEXray:CHANnel {v}` | A, B | Sets or queries the selected source channel of FlexRay decoding on the specified bus. (guide p. 96) |
| Bus 3 · Flexray | Channel | `:BUS3:FLEXray:CHANnel?` | `:BUS3:FLEXray:CHANnel {v}` | A, B | Sets or queries the selected source channel of FlexRay decoding on the specified bus. (guide p. 96) |
| Bus 4 · Flexray | Channel | `:BUS4:FLEXray:CHANnel?` | `:BUS4:FLEXray:CHANnel {v}` | A, B | Sets or queries the selected source channel of FlexRay decoding on the specified bus. (guide p. 96) |
| Bus 1 · LIN | Parity | `:BUS1:LIN:PARity?` | `:BUS1:LIN:PARity {v}` |  | Sets or queries whether the LIN decoding on the specified decoding bus includes the parity bit. (guide p. 96) |
| Bus 2 · LIN | Parity | `:BUS2:LIN:PARity?` | `:BUS2:LIN:PARity {v}` |  | Sets or queries whether the LIN decoding on the specified decoding bus includes the parity bit. (guide p. 96) |
| Bus 3 · LIN | Parity | `:BUS3:LIN:PARity?` | `:BUS3:LIN:PARity {v}` |  | Sets or queries whether the LIN decoding on the specified decoding bus includes the parity bit. (guide p. 96) |
| Bus 4 · LIN | Parity | `:BUS4:LIN:PARity?` | `:BUS4:LIN:PARity {v}` |  | Sets or queries whether the LIN decoding on the specified decoding bus includes the parity bit. (guide p. 96) |
| Bus 1 · LIN | Source | `:BUS1:LIN:SOURce?` | `:BUS1:LIN:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of LIN decoding on the specific bus. (guide p. 97) |
| Bus 2 · LIN | Source | `:BUS2:LIN:SOURce?` | `:BUS2:LIN:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of LIN decoding on the specific bus. (guide p. 97) |
| Bus 3 · LIN | Source | `:BUS3:LIN:SOURce?` | `:BUS3:LIN:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of LIN decoding on the specific bus. (guide p. 97) |
| Bus 4 · LIN | Source | `:BUS4:LIN:SOURce?` | `:BUS4:LIN:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of LIN decoding on the specific bus. (guide p. 97) |
| Bus 1 · LIN | Standard | `:BUS1:LIN:STANdard?` | `:BUS1:LIN:STANdard {v}` | V1X, V2X, MIXed | Sets or queries the version of LIN bus. (guide p. 98) |
| Bus 2 · LIN | Standard | `:BUS2:LIN:STANdard?` | `:BUS2:LIN:STANdard {v}` | V1X, V2X, MIXed | Sets or queries the version of LIN bus. (guide p. 98) |
| Bus 3 · LIN | Standard | `:BUS3:LIN:STANdard?` | `:BUS3:LIN:STANdard {v}` | V1X, V2X, MIXed | Sets or queries the version of LIN bus. (guide p. 98) |
| Bus 4 · LIN | Standard | `:BUS4:LIN:STANdard?` | `:BUS4:LIN:STANdard {v}` | V1X, V2X, MIXed | Sets or queries the version of LIN bus. (guide p. 98) |
| Bus 1 · IIS · Source | Clock | `:BUS1:IIS:SOURce:CLOCk?` | `:BUS1:IIS:SOURce:CLOCk {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of the I2S decoding. (guide p. 99) |
| Bus 2 · IIS · Source | Clock | `:BUS2:IIS:SOURce:CLOCk?` | `:BUS2:IIS:SOURce:CLOCk {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of the I2S decoding. (guide p. 99) |
| Bus 3 · IIS · Source | Clock | `:BUS3:IIS:SOURce:CLOCk?` | `:BUS3:IIS:SOURce:CLOCk {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of the I2S decoding. (guide p. 99) |
| Bus 4 · IIS · Source | Clock | `:BUS4:IIS:SOURce:CLOCk?` | `:BUS4:IIS:SOURce:CLOCk {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of the I2S decoding. (guide p. 99) |
| Bus 1 · IIS · Source | Data | `:BUS1:IIS:SOURce:DATA?` | `:BUS1:IIS:SOURce:DATA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2S decoding. (guide p. 100) |
| Bus 2 · IIS · Source | Data | `:BUS2:IIS:SOURce:DATA?` | `:BUS2:IIS:SOURce:DATA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2S decoding. (guide p. 100) |
| Bus 3 · IIS · Source | Data | `:BUS3:IIS:SOURce:DATA?` | `:BUS3:IIS:SOURce:DATA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2S decoding. (guide p. 100) |
| Bus 4 · IIS · Source | Data | `:BUS4:IIS:SOURce:DATA?` | `:BUS4:IIS:SOURce:DATA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2S decoding. (guide p. 100) |
| Bus 1 · IIS · Source | Wselect | `:BUS1:IIS:SOURce:WSELect?` | `:BUS1:IIS:SOURce:WSELect {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the audio channel of the I2S trigger. (guide p. 101) |
| Bus 2 · IIS · Source | Wselect | `:BUS2:IIS:SOURce:WSELect?` | `:BUS2:IIS:SOURce:WSELect {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the audio channel of the I2S trigger. (guide p. 101) |
| Bus 3 · IIS · Source | Wselect | `:BUS3:IIS:SOURce:WSELect?` | `:BUS3:IIS:SOURce:WSELect {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the audio channel of the I2S trigger. (guide p. 101) |
| Bus 4 · IIS · Source | Wselect | `:BUS4:IIS:SOURce:WSELect?` | `:BUS4:IIS:SOURce:WSELect {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the audio channel of the I2S trigger. (guide p. 101) |
| Bus 1 · IIS | Alignment | `:BUS1:IIS:ALIGnment?` | `:BUS1:IIS:ALIGnment {v}` | IIS, RJ, LJ | Sets or queries the the alignment mode of I2S decoding on the specified bus. (guide p. 102) |
| Bus 2 · IIS | Alignment | `:BUS2:IIS:ALIGnment?` | `:BUS2:IIS:ALIGnment {v}` | IIS, RJ, LJ | Sets or queries the the alignment mode of I2S decoding on the specified bus. (guide p. 102) |
| Bus 3 · IIS | Alignment | `:BUS3:IIS:ALIGnment?` | `:BUS3:IIS:ALIGnment {v}` | IIS, RJ, LJ | Sets or queries the the alignment mode of I2S decoding on the specified bus. (guide p. 102) |
| Bus 4 · IIS | Alignment | `:BUS4:IIS:ALIGnment?` | `:BUS4:IIS:ALIGnment {v}` | IIS, RJ, LJ | Sets or queries the the alignment mode of I2S decoding on the specified bus. (guide p. 102) |
| Bus 1 · IIS · Clock | Slope | `:BUS1:IIS:CLOCk:SLOPe?` | `:BUS1:IIS:CLOCk:SLOPe {v}` | NEGative, POSitive | Sets or queries the clock edge type of the I2S decoding. (guide p. 102) |
| Bus 2 · IIS · Clock | Slope | `:BUS2:IIS:CLOCk:SLOPe?` | `:BUS2:IIS:CLOCk:SLOPe {v}` | NEGative, POSitive | Sets or queries the clock edge type of the I2S decoding. (guide p. 102) |
| Bus 3 · IIS · Clock | Slope | `:BUS3:IIS:CLOCk:SLOPe?` | `:BUS3:IIS:CLOCk:SLOPe {v}` | NEGative, POSitive | Sets or queries the clock edge type of the I2S decoding. (guide p. 102) |
| Bus 4 · IIS · Clock | Slope | `:BUS4:IIS:CLOCk:SLOPe?` | `:BUS4:IIS:CLOCk:SLOPe {v}` | NEGative, POSitive | Sets or queries the clock edge type of the I2S decoding. (guide p. 102) |
| Bus 1 · IIS | Rwidth | `:BUS1:IIS:RWIDth?` | `:BUS1:IIS:RWIDth {v}` |  | Sets or queries the word size of the I2S decoding. (guide p. 103) |
| Bus 2 · IIS | Rwidth | `:BUS2:IIS:RWIDth?` | `:BUS2:IIS:RWIDth {v}` |  | Sets or queries the word size of the I2S decoding. (guide p. 103) |
| Bus 3 · IIS | Rwidth | `:BUS3:IIS:RWIDth?` | `:BUS3:IIS:RWIDth {v}` |  | Sets or queries the word size of the I2S decoding. (guide p. 103) |
| Bus 4 · IIS | Rwidth | `:BUS4:IIS:RWIDth?` | `:BUS4:IIS:RWIDth {v}` |  | Sets or queries the word size of the I2S decoding. (guide p. 103) |
| Bus 1 · IIS | Recewidth | `:BUS1:IIS:RECewidth?` | `:BUS1:IIS:RECewidth {v}` |  | Sets or queries the receive width of I2S decoding on the specified bus. (guide p. 104) |
| Bus 2 · IIS | Recewidth | `:BUS2:IIS:RECewidth?` | `:BUS2:IIS:RECewidth {v}` |  | Sets or queries the receive width of I2S decoding on the specified bus. (guide p. 104) |
| Bus 3 · IIS | Recewidth | `:BUS3:IIS:RECewidth?` | `:BUS3:IIS:RECewidth {v}` |  | Sets or queries the receive width of I2S decoding on the specified bus. (guide p. 104) |
| Bus 4 · IIS | Recewidth | `:BUS4:IIS:RECewidth?` | `:BUS4:IIS:RECewidth {v}` |  | Sets or queries the receive width of I2S decoding on the specified bus. (guide p. 104) |
| Bus 1 · IIS | Wslow | `:BUS1:IIS:WSLow?` | `:BUS1:IIS:WSLow {v}` | LEFT, RIGHt | Sets or queries the audio polarity of I2S decoding on the specified bus. (guide p. 104) |
| Bus 2 · IIS | Wslow | `:BUS2:IIS:WSLow?` | `:BUS2:IIS:WSLow {v}` | LEFT, RIGHt | Sets or queries the audio polarity of I2S decoding on the specified bus. (guide p. 104) |
| Bus 3 · IIS | Wslow | `:BUS3:IIS:WSLow?` | `:BUS3:IIS:WSLow {v}` | LEFT, RIGHt | Sets or queries the audio polarity of I2S decoding on the specified bus. (guide p. 104) |
| Bus 4 · IIS | Wslow | `:BUS4:IIS:WSLow?` | `:BUS4:IIS:WSLow {v}` | LEFT, RIGHt | Sets or queries the audio polarity of I2S decoding on the specified bus. (guide p. 104) |
| Bus 1 · IIS | Endian | `:BUS1:IIS:ENDian?` | `:BUS1:IIS:ENDian {v}` | MSB, LSB | Sets or queries the endian of I2S decoding on the specified bus. (guide p. 105) |
| Bus 2 · IIS | Endian | `:BUS2:IIS:ENDian?` | `:BUS2:IIS:ENDian {v}` | MSB, LSB | Sets or queries the endian of I2S decoding on the specified bus. (guide p. 105) |
| Bus 3 · IIS | Endian | `:BUS3:IIS:ENDian?` | `:BUS3:IIS:ENDian {v}` | MSB, LSB | Sets or queries the endian of I2S decoding on the specified bus. (guide p. 105) |
| Bus 4 · IIS | Endian | `:BUS4:IIS:ENDian?` | `:BUS4:IIS:ENDian {v}` | MSB, LSB | Sets or queries the endian of I2S decoding on the specified bus. (guide p. 105) |
| Bus 1 · IIS | Polarity | `:BUS1:IIS:POLarity?` | `:BUS1:IIS:POLarity {v}` | POSitive, NEGative | Sets or queries the data polarity of I2S decoding on the specified bus. (guide p. 106) |
| Bus 2 · IIS | Polarity | `:BUS2:IIS:POLarity?` | `:BUS2:IIS:POLarity {v}` | POSitive, NEGative | Sets or queries the data polarity of I2S decoding on the specified bus. (guide p. 106) |
| Bus 3 · IIS | Polarity | `:BUS3:IIS:POLarity?` | `:BUS3:IIS:POLarity {v}` | POSitive, NEGative | Sets or queries the data polarity of I2S decoding on the specified bus. (guide p. 106) |
| Bus 4 · IIS | Polarity | `:BUS4:IIS:POLarity?` | `:BUS4:IIS:POLarity {v}` | POSitive, NEGative | Sets or queries the data polarity of I2S decoding on the specified bus. (guide p. 106) |
| Bus 1 · M1553 | Source | `:BUS1:M1553:SOURce?` | `:BUS1:M1553:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the M1553 decoding. (guide p. 106) |
| Bus 2 · M1553 | Source | `:BUS2:M1553:SOURce?` | `:BUS2:M1553:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the M1553 decoding. (guide p. 106) |
| Bus 3 · M1553 | Source | `:BUS3:M1553:SOURce?` | `:BUS3:M1553:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the M1553 decoding. (guide p. 106) |
| Bus 4 · M1553 | Source | `:BUS4:M1553:SOURce?` | `:BUS4:M1553:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the M1553 decoding. (guide p. 106) |
| Bodeplot | Enable | `:BODeplot:ENABle?` | `:BODeplot:ENABle {v}` |  | Sets or queries the on/off status of the bode plot. (guide p. 108) |
| Bodeplot | Runstop | `:BODeplot:RUNStop?` | `:BODeplot:RUNStop {v}` |  | Sets or queries the run/stops status of the bode plot. (guide p. 108) |
| Bodeplot | Sweeptype | `:BODeplot:SWEeptype?` | `:BODeplot:SWEeptype {v}` | LOG, LINE | Sets or queries the sweep type of the bode plot. (guide p. 109) |
| Bodeplot · Ref | In | `:BODeplot:REF:IN?` | `:BODeplot:REF:IN {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the input source of the bode plot. (guide p. 109) |
| Bodeplot · Ref | Out | `:BODeplot:REF:OUT?` | `:BODeplot:REF:OUT {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the output source of the bode plot. (guide p. 110) |
| Bodeplot | Start | `:BODeplot:STARt?` | `:BODeplot:STARt {v}` |  | Sets or queries the start frequency of the sweep signal in the bode plot. The default unit is Hz. (guide p. 111) |
| Bodeplot | Stop | `:BODeplot:STOP?` | `:BODeplot:STOP {v}` |  | Sets or queries the stop frequency of the sweep signal in the bode plot. The default unit is Hz. (guide p. 111) |
| Bodeplot | Points | `:BODeplot:POINts?` | `:BODeplot:POINts {v}` |  | Sets or queries the number of sweep points per decade. (guide p. 112) |
| Bodeplot · Output | Voltage | `:BODeplot:OUTput:VOLTage?` | `:BODeplot:OUTput:VOLTage {v}` |  | Sets or queries the output voltage amplitude in the bode plot. The default unit of voltage is V. (guide p. 114) |
| Bodeplot · Afg | Source | `:BODeplot:AFG:SOURce?` | `:BODeplot:AFG:SOURce {v}` |  | Sets or queries the AFG output channel in the bode plot. (guide p. 114) |
| Bodeplot · Afg | Load | `:BODeplot:AFG:LOAD?` | `:BODeplot:AFG:LOAD {v}` | 50, INFinity | Sets or queries the AFG output impedance in the bode plot. (guide p. 115) |
| Channel 1 | Coupling | `:CHANnel1:COUPling?` | `:CHANnel1:COUPling {v}` | AC, DC, GND | Sets or queries the coupling mode of the specified channel. (guide p. 117) |
| Channel 2 | Coupling | `:CHANnel2:COUPling?` | `:CHANnel2:COUPling {v}` | AC, DC, GND | Sets or queries the coupling mode of the specified channel. (guide p. 117) |
| Channel 3 | Coupling | `:CHANnel3:COUPling?` | `:CHANnel3:COUPling {v}` | AC, DC, GND | Sets or queries the coupling mode of the specified channel. (guide p. 117) |
| Channel 4 | Coupling | `:CHANnel4:COUPling?` | `:CHANnel4:COUPling {v}` | AC, DC, GND | Sets or queries the coupling mode of the specified channel. (guide p. 117) |
| Channel 1 | Display | `:CHANnel1:DISPlay?` | `:CHANnel1:DISPlay {v}` |  | Enables or disables the specified channel; or queries the on/off status of the specified channel. (guide p. 118) |
| Channel 2 | Display | `:CHANnel2:DISPlay?` | `:CHANnel2:DISPlay {v}` |  | Enables or disables the specified channel; or queries the on/off status of the specified channel. (guide p. 118) |
| Channel 3 | Display | `:CHANnel3:DISPlay?` | `:CHANnel3:DISPlay {v}` |  | Enables or disables the specified channel; or queries the on/off status of the specified channel. (guide p. 118) |
| Channel 4 | Display | `:CHANnel4:DISPlay?` | `:CHANnel4:DISPlay {v}` |  | Enables or disables the specified channel; or queries the on/off status of the specified channel. (guide p. 118) |
| Channel 1 | Invert | `:CHANnel1:INVert?` | `:CHANnel1:INVert {v}` |  | Turns on or off the waveform invert for the specified channel; or queries the on/off status of the waveform invert for the specified channel |
| Channel 2 | Invert | `:CHANnel2:INVert?` | `:CHANnel2:INVert {v}` |  | Turns on or off the waveform invert for the specified channel; or queries the on/off status of the waveform invert for the specified channel |
| Channel 3 | Invert | `:CHANnel3:INVert?` | `:CHANnel3:INVert {v}` |  | Turns on or off the waveform invert for the specified channel; or queries the on/off status of the waveform invert for the specified channel |
| Channel 4 | Invert | `:CHANnel4:INVert?` | `:CHANnel4:INVert {v}` |  | Turns on or off the waveform invert for the specified channel; or queries the on/off status of the waveform invert for the specified channel |
| Channel 1 | Offset | `:CHANnel1:OFFSet?` | `:CHANnel1:OFFSet {v}` |  | Sets or queries the vertical offset of the specified channel. The default unit is V. (guide p. 119) |
| Channel 2 | Offset | `:CHANnel2:OFFSet?` | `:CHANnel2:OFFSet {v}` |  | Sets or queries the vertical offset of the specified channel. The default unit is V. (guide p. 119) |
| Channel 3 | Offset | `:CHANnel3:OFFSet?` | `:CHANnel3:OFFSet {v}` |  | Sets or queries the vertical offset of the specified channel. The default unit is V. (guide p. 119) |
| Channel 4 | Offset | `:CHANnel4:OFFSet?` | `:CHANnel4:OFFSet {v}` |  | Sets or queries the vertical offset of the specified channel. The default unit is V. (guide p. 119) |
| Channel 1 | Tcalibrate | `:CHANnel1:TCALibrate?` | `:CHANnel1:TCALibrate {v}` |  | Sets or queries the delay calibration time (used to calibrate the zero offset of the corresponding channel) of the specified channel. The un |
| Channel 2 | Tcalibrate | `:CHANnel2:TCALibrate?` | `:CHANnel2:TCALibrate {v}` |  | Sets or queries the delay calibration time (used to calibrate the zero offset of the corresponding channel) of the specified channel. The un |
| Channel 3 | Tcalibrate | `:CHANnel3:TCALibrate?` | `:CHANnel3:TCALibrate {v}` |  | Sets or queries the delay calibration time (used to calibrate the zero offset of the corresponding channel) of the specified channel. The un |
| Channel 4 | Tcalibrate | `:CHANnel4:TCALibrate?` | `:CHANnel4:TCALibrate {v}` |  | Sets or queries the delay calibration time (used to calibrate the zero offset of the corresponding channel) of the specified channel. The un |
| Channel 1 | Scale | `:CHANnel1:SCALe?` | `:CHANnel1:SCALe {v}` |  | Sets or queries the vertical scale of the specified channel. Its default unit is V/div. (guide p. 121) |
| Channel 2 | Scale | `:CHANnel2:SCALe?` | `:CHANnel2:SCALe {v}` |  | Sets or queries the vertical scale of the specified channel. Its default unit is V/div. (guide p. 121) |
| Channel 3 | Scale | `:CHANnel3:SCALe?` | `:CHANnel3:SCALe {v}` |  | Sets or queries the vertical scale of the specified channel. Its default unit is V/div. (guide p. 121) |
| Channel 4 | Scale | `:CHANnel4:SCALe?` | `:CHANnel4:SCALe {v}` |  | Sets or queries the vertical scale of the specified channel. Its default unit is V/div. (guide p. 121) |
| Channel 1 | Impedance | `:CHANnel1:IMPedance?` | `:CHANnel1:IMPedance {v}` | OMEG, FIFTy | Sets or queries the input impedance of the specified analog channel. (guide p. 122) |
| Channel 2 | Impedance | `:CHANnel2:IMPedance?` | `:CHANnel2:IMPedance {v}` | OMEG, FIFTy | Sets or queries the input impedance of the specified analog channel. (guide p. 122) |
| Channel 3 | Impedance | `:CHANnel3:IMPedance?` | `:CHANnel3:IMPedance {v}` | OMEG, FIFTy | Sets or queries the input impedance of the specified analog channel. (guide p. 122) |
| Channel 4 | Impedance | `:CHANnel4:IMPedance?` | `:CHANnel4:IMPedance {v}` | OMEG, FIFTy | Sets or queries the input impedance of the specified analog channel. (guide p. 122) |
| Channel 1 | Bvoltage | `:CHANnel1:BVOLtage?` | `:CHANnel1:BVOLtage {v}` |  | Sets or queries the bias voltage of the probe being connected to the specified channel. The default unit is V. (guide p. 123) |
| Channel 2 | Bvoltage | `:CHANnel2:BVOLtage?` | `:CHANnel2:BVOLtage {v}` |  | Sets or queries the bias voltage of the probe being connected to the specified channel. The default unit is V. (guide p. 123) |
| Channel 3 | Bvoltage | `:CHANnel3:BVOLtage?` | `:CHANnel3:BVOLtage {v}` |  | Sets or queries the bias voltage of the probe being connected to the specified channel. The default unit is V. (guide p. 123) |
| Channel 4 | Bvoltage | `:CHANnel4:BVOLtage?` | `:CHANnel4:BVOLtage {v}` |  | Sets or queries the bias voltage of the probe being connected to the specified channel. The default unit is V. (guide p. 123) |
| Channel 1 | Probe | `:CHANnel1:PROBe?` | `:CHANnel1:PROBe {v}` |  | Sets or queries the probe ratio of the specified analog channel. (guide p. 124) |
| Channel 2 | Probe | `:CHANnel2:PROBe?` | `:CHANnel2:PROBe {v}` |  | Sets or queries the probe ratio of the specified analog channel. (guide p. 124) |
| Channel 3 | Probe | `:CHANnel3:PROBe?` | `:CHANnel3:PROBe {v}` |  | Sets or queries the probe ratio of the specified analog channel. (guide p. 124) |
| Channel 4 | Probe | `:CHANnel4:PROBe?` | `:CHANnel4:PROBe {v}` |  | Sets or queries the probe ratio of the specified analog channel. (guide p. 124) |
| Channel 1 · Probe | Delay | `:CHANnel1:PROBe:DELay?` | `:CHANnel1:PROBe:DELay {v}` |  | Sets or queries the probe delay time of the specified channel. (guide p. 125) |
| Channel 2 · Probe | Delay | `:CHANnel2:PROBe:DELay?` | `:CHANnel2:PROBe:DELay {v}` |  | Sets or queries the probe delay time of the specified channel. (guide p. 125) |
| Channel 3 · Probe | Delay | `:CHANnel3:PROBe:DELay?` | `:CHANnel3:PROBe:DELay {v}` |  | Sets or queries the probe delay time of the specified channel. (guide p. 125) |
| Channel 4 · Probe | Delay | `:CHANnel4:PROBe:DELay?` | `:CHANnel4:PROBe:DELay {v}` |  | Sets or queries the probe delay time of the specified channel. (guide p. 125) |
| Channel 1 · Probe | Bias | `:CHANnel1:PROBe:BIAS?` | `:CHANnel1:PROBe:BIAS {v}` |  | Sets or queries the probe bias voltage for the specified channel. (guide p. 125) |
| Channel 2 · Probe | Bias | `:CHANnel2:PROBe:BIAS?` | `:CHANnel2:PROBe:BIAS {v}` |  | Sets or queries the probe bias voltage for the specified channel. (guide p. 125) |
| Channel 3 · Probe | Bias | `:CHANnel3:PROBe:BIAS?` | `:CHANnel3:PROBe:BIAS {v}` |  | Sets or queries the probe bias voltage for the specified channel. (guide p. 125) |
| Channel 4 · Probe | Bias | `:CHANnel4:PROBe:BIAS?` | `:CHANnel4:PROBe:BIAS {v}` |  | Sets or queries the probe bias voltage for the specified channel. (guide p. 125) |
| Channel 1 · Probe | Extattenuation | `:CHANnel1:PROBe:EXTattenuation?` | `:CHANnel1:PROBe:EXTattenuation {v}` |  | Sets or queries the external attenuation of the specified probe. (guide p. 127) |
| Channel 2 · Probe | Extattenuation | `:CHANnel2:PROBe:EXTattenuation?` | `:CHANnel2:PROBe:EXTattenuation {v}` |  | Sets or queries the external attenuation of the specified probe. (guide p. 127) |
| Channel 3 · Probe | Extattenuation | `:CHANnel3:PROBe:EXTattenuation?` | `:CHANnel3:PROBe:EXTattenuation {v}` |  | Sets or queries the external attenuation of the specified probe. (guide p. 127) |
| Channel 4 · Probe | Extattenuation | `:CHANnel4:PROBe:EXTattenuation?` | `:CHANnel4:PROBe:EXTattenuation {v}` |  | Sets or queries the external attenuation of the specified probe. (guide p. 127) |
| Channel 1 · Label | Show | `:CHANnel1:LABel:SHOW?` | `:CHANnel1:LABel:SHOW {v}` |  | Sets or queries whether to display the label of the specified channel. (guide p. 128) |
| Channel 2 · Label | Show | `:CHANnel2:LABel:SHOW?` | `:CHANnel2:LABel:SHOW {v}` |  | Sets or queries whether to display the label of the specified channel. (guide p. 128) |
| Channel 3 · Label | Show | `:CHANnel3:LABel:SHOW?` | `:CHANnel3:LABel:SHOW {v}` |  | Sets or queries whether to display the label of the specified channel. (guide p. 128) |
| Channel 4 · Label | Show | `:CHANnel4:LABel:SHOW?` | `:CHANnel4:LABel:SHOW {v}` |  | Sets or queries whether to display the label of the specified channel. (guide p. 128) |
| Channel 1 · Label | Content | `:CHANnel1:LABel:CONTent?` | `:CHANnel1:LABel:CONTent {v}` |  | Sets or queries the label of the specified channel. (guide p. 129) |
| Channel 2 · Label | Content | `:CHANnel2:LABel:CONTent?` | `:CHANnel2:LABel:CONTent {v}` |  | Sets or queries the label of the specified channel. (guide p. 129) |
| Channel 3 · Label | Content | `:CHANnel3:LABel:CONTent?` | `:CHANnel3:LABel:CONTent {v}` |  | Sets or queries the label of the specified channel. (guide p. 129) |
| Channel 4 · Label | Content | `:CHANnel4:LABel:CONTent?` | `:CHANnel4:LABel:CONTent {v}` |  | Sets or queries the label of the specified channel. (guide p. 129) |
| Channel 1 | Units | `:CHANnel1:UNITs?` | `:CHANnel1:UNITs {v}` | WATT, AMPere, VOLTage, UNKNown | Sets or queries the amplitude display unit of the specified analog channel. (guide p. 129) |
| Channel 2 | Units | `:CHANnel2:UNITs?` | `:CHANnel2:UNITs {v}` | WATT, AMPere, VOLTage, UNKNown | Sets or queries the amplitude display unit of the specified analog channel. (guide p. 129) |
| Channel 3 | Units | `:CHANnel3:UNITs?` | `:CHANnel3:UNITs {v}` | WATT, AMPere, VOLTage, UNKNown | Sets or queries the amplitude display unit of the specified analog channel. (guide p. 129) |
| Channel 4 | Units | `:CHANnel4:UNITs?` | `:CHANnel4:UNITs {v}` | WATT, AMPere, VOLTage, UNKNown | Sets or queries the amplitude display unit of the specified analog channel. (guide p. 129) |
| Channel 1 | Vernier | `:CHANnel1:VERNier?` | `:CHANnel1:VERNier {v}` |  | Enables or disables the fine adjustment of the vertical scale of the specified channel; or queries the on/off status of the fine adjustment  |
| Channel 2 | Vernier | `:CHANnel2:VERNier?` | `:CHANnel2:VERNier {v}` |  | Enables or disables the fine adjustment of the vertical scale of the specified channel; or queries the on/off status of the fine adjustment  |
| Channel 3 | Vernier | `:CHANnel3:VERNier?` | `:CHANnel3:VERNier {v}` |  | Enables or disables the fine adjustment of the vertical scale of the specified channel; or queries the on/off status of the fine adjustment  |
| Channel 4 | Vernier | `:CHANnel4:VERNier?` | `:CHANnel4:VERNier {v}` |  | Enables or disables the fine adjustment of the vertical scale of the specified channel; or queries the on/off status of the fine adjustment  |
| Channel 1 | Position | `:CHANnel1:POSition?` | `:CHANnel1:POSition {v}` |  | Sets or queries the bias voltage of the specified channel. The default unit is V. (guide p. 131) |
| Channel 2 | Position | `:CHANnel2:POSition?` | `:CHANnel2:POSition {v}` |  | Sets or queries the bias voltage of the specified channel. The default unit is V. (guide p. 131) |
| Channel 3 | Position | `:CHANnel3:POSition?` | `:CHANnel3:POSition {v}` |  | Sets or queries the bias voltage of the specified channel. The default unit is V. (guide p. 131) |
| Channel 4 | Position | `:CHANnel4:POSition?` | `:CHANnel4:POSition {v}` |  | Sets or queries the bias voltage of the specified channel. The default unit is V. (guide p. 131) |
| Counter | Enable | `:COUNter:ENABle?` | `:COUNter:ENABle {v}` |  | Enables or disables the frequency counter; or queries the on/off status of the frequency counter. (guide p. 132) |
| Counter | Source | `:COUNter:SOURce?` | `:COUNter:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, EXT | Sets or queries the source of the frequency counter. (guide p. 133) |
| Counter | Mode | `:COUNter:MODE?` | `:COUNter:MODE {v}` | FREQuency, PERiod, TOTalize | Sets or queries the mode of the frequency counter. (guide p. 134) |
| Counter | Ndigits | `:COUNter:NDIGits?` | `:COUNter:NDIGits {v}` |  | Sets or queries the resolution of the frequency counter. (guide p. 135) |
| Counter · Statistic | Enable | `:COUNter:STATistic:ENABle?` | `:COUNter:STATistic:ENABle {v}` |  | Enables or disables the statistical function of the frequency counter; or queries the on/off status of the statistical function of the frequ |
| Cursor | Mode | `:CURSor:MODE?` | `:CURSor:MODE {v}` | OFF, MANual, TRACk, XY | Sets or queries the mode of the cursor measurement. (guide p. 139) |
| Cursor · Measure | Indicator | `:CURSor:MEASure:INDicator?` | `:CURSor:MEASure:INDicator {v}` |  | Sets or queries the on/off status of the indicator for the measurement function. (guide p. 140) |
| Cursor · Manual | Type | `:CURSor:MANual:TYPE?` | `:CURSor:MANual:TYPE {v}` | TIME, AMPLitude | Sets or queries the cursor type in the manual mode of cursor measurement. (guide p. 142) |
| Cursor · Manual | Source | `:CURSor:MANual:SOURce?` | `:CURSor:MANual:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, MATH2, MATH3, MATH4, NONE | Sets or queries the channel source of the manual mode of cursor measurement. (guide p. 142) |
| Cursor · Manual | Cax | `:CURSor:MANual:CAX?` | `:CURSor:MANual:CAX {v}` |  | Sets or queries the horizontal position of Cursor A in the manual mode of cursor measurement. (guide p. 144) |
| Cursor · Manual | Cay | `:CURSor:MANual:CAY?` | `:CURSor:MANual:CAY {v}` |  | Sets or queries the vertical position of Cursor A in the manual mode of cursor measurement. (guide p. 145) |
| Cursor · Manual | Cbx | `:CURSor:MANual:CBX?` | `:CURSor:MANual:CBX {v}` |  | Sets or queries the horizontal position of Cursor B in the manual mode of cursor measurement. (guide p. 146) |
| Cursor · Manual | Cby | `:CURSor:MANual:CBY?` | `:CURSor:MANual:CBY {v}` |  | Sets or queries the vertical position of Cursor B in the manual mode of cursor measurement. (guide p. 146) |
| Cursor · Track | Source1 | `:CURSor:TRACk:SOURce1?` | `:CURSor:TRACk:SOURce1 {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, MATH2, MATH3, MATH4, NONE | Sets or queries the channel source of Cursor A in the track mode of cursor measurement. (guide p. 151) |
| Cursor · Track | Source2 | `:CURSor:TRACk:SOURce2?` | `:CURSor:TRACk:SOURce2 {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, MATH2, MATH3, MATH4, NONE | Sets or queries the channel source of Cursor B in the track mode of cursor measurement. (guide p. 152) |
| Cursor · Track | Cax | `:CURSor:TRACk:CAX?` | `:CURSor:TRACk:CAX {v}` |  | Sets or queries the horizontal position of Cursor A in the track mode of cursor measurement. (guide p. 153) |
| Cursor · Track | Cbx | `:CURSor:TRACk:CBX?` | `:CURSor:TRACk:CBX {v}` |  | Sets or queries the horizontal position of Cursor B in the track mode of cursor measurement. (guide p. 153) |
| Cursor · Track | Cay | `:CURSor:TRACk:CAY?` | `:CURSor:TRACk:CAY {v}` |  | Sets or queries the vertical position of Cursor A in the track mode of cursor measurement. (guide p. 154) |
| Cursor · Track | Cby | `:CURSor:TRACk:CBY?` | `:CURSor:TRACk:CBY {v}` |  | Sets or queries the vertical position of Cursor B in the track mode of cursor measurement. (guide p. 154) |
| Cursor · Track | Mode | `:CURSor:TRACk:MODE?` | `:CURSor:TRACk:MODE {v}` | Y, X | Sets or queries the axis in the track mode of cursor measurement. (guide p. 159) |
| Cursor · Xy | Ax | `:CURSor:XY:AX?` | `:CURSor:XY:AX {v}` |  | Sets or queries the horizontal position of Cursor A in the XY cursor measurement mode. Related to the current vertical scale and vertical of |
| Cursor · Xy | Bx | `:CURSor:XY:BX?` | `:CURSor:XY:BX {v}` |  | Sets or queries the horizontal position of Cursor B in the XY cursor measurement mode. (guide p. 160) |
| Cursor · Xy | Ay | `:CURSor:XY:AY?` | `:CURSor:XY:AY {v}` |  | Sets or queries the vertical position of Cursor A in the XY cursor measurement mode. Related to the current vertical scale and vertical offs |
| Cursor · Xy | By | `:CURSor:XY:BY?` | `:CURSor:XY:BY {v}` |  | Sets or queries the vertical position of Cursor B in the XY cursor measurement mode. (guide p. 161) |
| Display · Grading | Time | `:DISPlay:GRADing:TIME?` | `:DISPlay:GRADing:TIME {v}` | MIN, 0.1, 0.2, 0.5, 1, 2, 5, 10, INFinite | Sets or queries the persistence time. The default unit is s. (guide p. 166) |
| Display | Wbrightness | `:DISPlay:WBRightness?` | `:DISPlay:WBRightness {v}` |  | Sets or queries the brightness of the waveform on the screen, expressed in percentage. (guide p. 166) |
| Display | Grid | `:DISPlay:GRID?` | `:DISPlay:GRID {v}` | FULL, HALF, NONE | Sets or queries the display type of the screen grid. (guide p. 167) |
| Display | Gbrightness | `:DISPlay:GBRightness?` | `:DISPlay:GBRightness {v}` |  | Sets or queries the brightness of the screen grid, expressed in percentage. (guide p. 168) |
| Display | Cbrightness | `:DISPlay:CBRightness?` | `:DISPlay:CBRightness {v}` |  | Sets or queries the brightness of the cursor, expressed in percentage. (guide p. 168) |
| Display | Rulers | `:DISPlay:RULers?` | `:DISPlay:RULers {v}` |  | Enables or disables the display of the scale ruler; or queries the on/off status of the scale ruler. (guide p. 169) |
| Display | Color | `:DISPlay:COLor?` | `:DISPlay:COLor {v}` |  | Enables or disables the color grade display; or queries the on/off status of the color grade display. (guide p. 170) |
| Display | Whold | `:DISPlay:WHOLd?` | `:DISPlay:WHOLd {v}` |  | Sets to enable or disable the waveform freezing function; queries whether to enable or disable the waveform freezing function. (guide p. 171 |
| DVM | Enable | `:DVM:ENABle?` | `:DVM:ENABle {v}` |  | Enables or disables the digital voltmeter; or queries the on/off status of the digital voltmeter. (guide p. 172) |
| DVM | Source | `:DVM:SOURce?` | `:DVM:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the digital voltmeter. (guide p. 172) |
| DVM | Mode | `:DVM:MODE?` | `:DVM:MODE {v}` | ACRMs, DC, DCRMs | Sets or queries the mode of digital voltmeter. (guide p. 173) |
| Histogram | Enable | `:HISTogram:ENABle?` | `:HISTogram:ENABle {v}` |  | Enables or disables the histogram function; or queries the on/off status of the histogram. (guide p. 175) |
| Histogram | Type | `:HISTogram:TYPE?` | `:HISTogram:TYPE {v}` | HORizontal, VERTical | Sets or queries the type of the histogram. (guide p. 175) |
| Histogram | Source | `:HISTogram:SOURce?` | `:HISTogram:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the histogram. (guide p. 176) |
| Histogram | Height | `:HISTogram:HEIGht?` | `:HISTogram:HEIGht {v}` |  | Sets or queries the height of the histogram. (guide p. 177) |
| Histogram · Range | Left | `:HISTogram:RANGe:LEFT?` | `:HISTogram:RANGe:LEFT {v}` |  | Sets or queries the left limit of the histogram. (guide p. 177) |
| Histogram · Range | Right | `:HISTogram:RANGe:RIGHt?` | `:HISTogram:RANGe:RIGHt {v}` |  | Sets or queries the right limit of the histogram. (guide p. 178) |
| Histogram · Range | Top | `:HISTogram:RANGe:TOP?` | `:HISTogram:RANGe:TOP {v}` |  | Sets or queries the top limit of the histogram. (guide p. 179) |
| Histogram · Range | Bottom | `:HISTogram:RANGe:BOTTom?` | `:HISTogram:RANGe:BOTTom {v}` |  | Sets or queries the bottom limit of the histogram. (guide p. 180) |
| LA | Enable | `:LA:ENABle?` | `:LA:ENABle {v}` |  | Sets to enable or disable the LA function; queries whether the LA function is enabled. (guide p. 190) |
| LA | Active | `:LA:ACTive?` | `:LA:ACTive {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, NONE | Sets or queries the current activate channel. (guide p. 191) |
| LA | Position | `:LA:POSition?` | `:LA:POSition {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15 | Switches the position of the specified digital channel and that of the currently activated channel in the waveform view. Queries the specifi |
| LA | Autosort | `:LA:AUTosort?` | `:LA:AUTosort {v}` | D0D15, D15D0 | Sets the auto sorting mode for the waveforms of the enabled channels. (guide p. 193) |
| LA 1 · Pod | Display | `:LA:POD1:DISPlay?` | `:LA:POD1:DISPlay {v}` |  | Enables or disables the specified default channel group, or queries the on/off status of the specified default channel group. (guide p. 195) |
| LA 2 · Pod | Display | `:LA:POD2:DISPlay?` | `:LA:POD2:DISPlay {v}` |  | Enables or disables the specified default channel group, or queries the on/off status of the specified default channel group. (guide p. 195) |
| LA 3 · Pod | Display | `:LA:POD3:DISPlay?` | `:LA:POD3:DISPlay {v}` |  | Enables or disables the specified default channel group, or queries the on/off status of the specified default channel group. (guide p. 195) |
| LA 4 · Pod | Display | `:LA:POD4:DISPlay?` | `:LA:POD4:DISPlay {v}` |  | Enables or disables the specified default channel group, or queries the on/off status of the specified default channel group. (guide p. 195) |
| LA 1 · Pod | Threshold | `:LA:POD1:THReshold?` | `:LA:POD1:THReshold {v}` |  | Sets or queries the threshold of the specified default channel group. The default unit is V. (guide p. 196) |
| LA 2 · Pod | Threshold | `:LA:POD2:THReshold?` | `:LA:POD2:THReshold {v}` |  | Sets or queries the threshold of the specified default channel group. The default unit is V. (guide p. 196) |
| LA 3 · Pod | Threshold | `:LA:POD3:THReshold?` | `:LA:POD3:THReshold {v}` |  | Sets or queries the threshold of the specified default channel group. The default unit is V. (guide p. 196) |
| LA 4 · Pod | Threshold | `:LA:POD4:THReshold?` | `:LA:POD4:THReshold {v}` |  | Sets or queries the threshold of the specified default channel group. The default unit is V. (guide p. 196) |
| LA 1 · Pod · Label | Enable | `:LA:POD1:LABel:ENABle?` | `:LA:POD1:LABel:ENABle {v}` |  | Sets or queries the on/off status of the label display of the specified digital channel group. (guide p. 196) |
| LA 2 · Pod · Label | Enable | `:LA:POD2:LABel:ENABle?` | `:LA:POD2:LABel:ENABle {v}` |  | Sets or queries the on/off status of the label display of the specified digital channel group. (guide p. 196) |
| LA 3 · Pod · Label | Enable | `:LA:POD3:LABel:ENABle?` | `:LA:POD3:LABel:ENABle {v}` |  | Sets or queries the on/off status of the label display of the specified digital channel group. (guide p. 196) |
| LA 4 · Pod · Label | Enable | `:LA:POD4:LABel:ENABle?` | `:LA:POD4:LABel:ENABle {v}` |  | Sets or queries the on/off status of the label display of the specified digital channel group. (guide p. 196) |
| LA | Size | `:LA:SIZE?` | `:LA:SIZE {v}` | SMALl, LARGe, MEDium | Sets or queries the size of the waveforms of the enabled channel on the screen. (guide p. 198) |
| LA · Probecal | Delay | `:LA:PROBecal:DELay?` | `:LA:PROBecal:DELay {v}` |  | Sets or queries the delay time of the logic analyzer probe. The unit is s. (guide p. 198) |
| LA · Layer | Active | `:LA:LAYer:ACTive?` | `:LA:LAYer:ACTive {v}` |  | Sets or queries whether to set the waveform of the digital channel as the sticky display. (guide p. 199) |
| Mask | Enable | `:MASK:ENABle?` | `:MASK:ENABle {v}` |  | Enables or disables the pass/fail test function; or queries the on/off status of the pass/ fail test function. (guide p. 209) |
| Mask | Source | `:MASK:SOURce?` | `:MASK:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source of the pass/fail test. (guide p. 210) |
| Mask | Operate | `:MASK:OPERate?` | `:MASK:OPERate {v}` | RUN, STOP | Starts or stops the pass/fail test; or queries the operating status of the pass/fail test. (guide p. 211) |
| Mask | X | `:MASK:X?` | `:MASK:X {v}` |  | Sets or queries the horizontal adjustment parameter of the pass/fail test mask. The default unit is div. (guide p. 211) |
| Mask | Y | `:MASK:Y?` | `:MASK:Y {v}` |  | Sets or queries the vertical adjustment parameter of the pass/fail test mask. The default unit is div. (guide p. 212) |
| Mask · Output | Enable | `:MASK:OUTPut:ENABle?` | `:MASK:OUTPut:ENABle {v}` |  | Sets or queries the output on/off status of the rear-panel [AUX OUT] connector. (guide p. 215) |
| Mask · Output | Event | `:MASK:OUTPut:EVENt?` | `:MASK:OUTPut:EVENt {v}` | FAIL, PASS | Sets or queries the output event. (guide p. 216) |
| Mask · Output | Time | `:MASK:OUTPut:TIME?` | `:MASK:OUTPut:TIME {v}` |  | Sets or queries the output pulse time. (guide p. 216) |
| Math 1 | Display | `:MATH1:DISPlay?` | `:MATH1:DISPlay {v}` |  | Enables or disables the math operation function; or queries the on/off status of the math operation function. (guide p. 220) |
| Math 2 | Display | `:MATH2:DISPlay?` | `:MATH2:DISPlay {v}` |  | Enables or disables the math operation function; or queries the on/off status of the math operation function. (guide p. 220) |
| Math 3 | Display | `:MATH3:DISPlay?` | `:MATH3:DISPlay {v}` |  | Enables or disables the math operation function; or queries the on/off status of the math operation function. (guide p. 220) |
| Math 4 | Display | `:MATH4:DISPlay?` | `:MATH4:DISPlay {v}` |  | Enables or disables the math operation function; or queries the on/off status of the math operation function. (guide p. 220) |
| Math 1 | Operator | `:MATH1:OPERator?` | `:MATH1:OPERator {v}` | ADD, SUBTract, MULTiply, DIVision, AND, OR, XOR, NOT, FFT, INTG, DIFF, SQRT, LG, LN, EXP, ABS, LPASs, HPASs, BPASs, B… | Sets or queries the operator of math operation. (guide p. 221) |
| Math 2 | Operator | `:MATH2:OPERator?` | `:MATH2:OPERator {v}` | ADD, SUBTract, MULTiply, DIVision, AND, OR, XOR, NOT, FFT, INTG, DIFF, SQRT, LG, LN, EXP, ABS, LPASs, HPASs, BPASs, B… | Sets or queries the operator of math operation. (guide p. 221) |
| Math 3 | Operator | `:MATH3:OPERator?` | `:MATH3:OPERator {v}` | ADD, SUBTract, MULTiply, DIVision, AND, OR, XOR, NOT, FFT, INTG, DIFF, SQRT, LG, LN, EXP, ABS, LPASs, HPASs, BPASs, B… | Sets or queries the operator of math operation. (guide p. 221) |
| Math 4 | Operator | `:MATH4:OPERator?` | `:MATH4:OPERator {v}` | ADD, SUBTract, MULTiply, DIVision, AND, OR, XOR, NOT, FFT, INTG, DIFF, SQRT, LG, LN, EXP, ABS, LPASs, HPASs, BPASs, B… | Sets or queries the operator of math operation. (guide p. 221) |
| Math 1 | Source1 | `:MATH1:SOURce1?` | `:MATH1:SOURce1 {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, REF1, REF2, REF3, REF4, REF5, REF6, REF7, REF8, REF9, REF10, MATH1, MATH2, MA… | Sets or queries the source or Source A of arithmetic operation/function operation/ filter operation. (guide p. 222) |
| Math 2 | Source1 | `:MATH2:SOURce1?` | `:MATH2:SOURce1 {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, REF1, REF2, REF3, REF4, REF5, REF6, REF7, REF8, REF9, REF10, MATH1, MATH2, MA… | Sets or queries the source or Source A of arithmetic operation/function operation/ filter operation. (guide p. 222) |
| Math 3 | Source1 | `:MATH3:SOURce1?` | `:MATH3:SOURce1 {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, REF1, REF2, REF3, REF4, REF5, REF6, REF7, REF8, REF9, REF10, MATH1, MATH2, MA… | Sets or queries the source or Source A of arithmetic operation/function operation/ filter operation. (guide p. 222) |
| Math 4 | Source1 | `:MATH4:SOURce1?` | `:MATH4:SOURce1 {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, REF1, REF2, REF3, REF4, REF5, REF6, REF7, REF8, REF9, REF10, MATH1, MATH2, MA… | Sets or queries the source or Source A of arithmetic operation/function operation/ filter operation. (guide p. 222) |
| Math 1 | Lsource1 | `:MATH1:LSOurce1?` | `:MATH1:LSOurce1 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source A of the logic operation. (guide p. 225) |
| Math 2 | Lsource1 | `:MATH2:LSOurce1?` | `:MATH2:LSOurce1 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source A of the logic operation. (guide p. 225) |
| Math 3 | Lsource1 | `:MATH3:LSOurce1?` | `:MATH3:LSOurce1 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source A of the logic operation. (guide p. 225) |
| Math 4 | Lsource1 | `:MATH4:LSOurce1?` | `:MATH4:LSOurce1 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source A of the logic operation. (guide p. 225) |
| Math 1 | Lsource2 | `:MATH1:LSOurce2?` | `:MATH1:LSOurce2 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source B of the logic operation. (guide p. 226) |
| Math 2 | Lsource2 | `:MATH2:LSOurce2?` | `:MATH2:LSOurce2 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source B of the logic operation. (guide p. 226) |
| Math 3 | Lsource2 | `:MATH3:LSOurce2?` | `:MATH3:LSOurce2 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source B of the logic operation. (guide p. 226) |
| Math 4 | Lsource2 | `:MATH4:LSOurce2?` | `:MATH4:LSOurce2 {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries Source B of the logic operation. (guide p. 226) |
| Math 1 | Scale | `:MATH1:SCALe?` | `:MATH1:SCALe {v}` |  | Sets or queries the vertical scale of the operation results. The unit is related to the currently selected operator and the unit selected by |
| Math 2 | Scale | `:MATH2:SCALe?` | `:MATH2:SCALe {v}` |  | Sets or queries the vertical scale of the operation results. The unit is related to the currently selected operator and the unit selected by |
| Math 3 | Scale | `:MATH3:SCALe?` | `:MATH3:SCALe {v}` |  | Sets or queries the vertical scale of the operation results. The unit is related to the currently selected operator and the unit selected by |
| Math 4 | Scale | `:MATH4:SCALe?` | `:MATH4:SCALe {v}` |  | Sets or queries the vertical scale of the operation results. The unit is related to the currently selected operator and the unit selected by |
| Math 1 | Offset | `:MATH1:OFFSet?` | `:MATH1:OFFSet {v}` |  | Sets or queries the vertical offset of the operation results. The unit is related to the currently selected operator and the unit selected b |
| Math 2 | Offset | `:MATH2:OFFSet?` | `:MATH2:OFFSet {v}` |  | Sets or queries the vertical offset of the operation results. The unit is related to the currently selected operator and the unit selected b |
| Math 3 | Offset | `:MATH3:OFFSet?` | `:MATH3:OFFSet {v}` |  | Sets or queries the vertical offset of the operation results. The unit is related to the currently selected operator and the unit selected b |
| Math 4 | Offset | `:MATH4:OFFSet?` | `:MATH4:OFFSet {v}` |  | Sets or queries the vertical offset of the operation results. The unit is related to the currently selected operator and the unit selected b |
| Math 1 | Invert | `:MATH1:INVert?` | `:MATH1:INVert {v}` |  | Enables or disables the inverted display of the operation results; or queries the on/off status of the inverted display of the operation res |
| Math 2 | Invert | `:MATH2:INVert?` | `:MATH2:INVert {v}` |  | Enables or disables the inverted display of the operation results; or queries the on/off status of the inverted display of the operation res |
| Math 3 | Invert | `:MATH3:INVert?` | `:MATH3:INVert {v}` |  | Enables or disables the inverted display of the operation results; or queries the on/off status of the inverted display of the operation res |
| Math 4 | Invert | `:MATH4:INVert?` | `:MATH4:INVert {v}` |  | Enables or disables the inverted display of the operation results; or queries the on/off status of the inverted display of the operation res |
| Math 1 | Grid | `:MATH1:GRID?` | `:MATH1:GRID {v}` | FULL, HALF, NONE | Sets or queries the grid type of the math operation display. (guide p. 229) |
| Math 2 | Grid | `:MATH2:GRID?` | `:MATH2:GRID {v}` | FULL, HALF, NONE | Sets or queries the grid type of the math operation display. (guide p. 229) |
| Math 3 | Grid | `:MATH3:GRID?` | `:MATH3:GRID {v}` | FULL, HALF, NONE | Sets or queries the grid type of the math operation display. (guide p. 229) |
| Math 4 | Grid | `:MATH4:GRID?` | `:MATH4:GRID {v}` | FULL, HALF, NONE | Sets or queries the grid type of the math operation display. (guide p. 229) |
| Math 1 | Expand | `:MATH1:EXPand?` | `:MATH1:EXPand {v}` | GND, CENTer | Sets or queries the vertical expansion type of math operation. (guide p. 230) |
| Math 2 | Expand | `:MATH2:EXPand?` | `:MATH2:EXPand {v}` | GND, CENTer | Sets or queries the vertical expansion type of math operation. (guide p. 230) |
| Math 3 | Expand | `:MATH3:EXPand?` | `:MATH3:EXPand {v}` | GND, CENTer | Sets or queries the vertical expansion type of math operation. (guide p. 230) |
| Math 4 | Expand | `:MATH4:EXPand?` | `:MATH4:EXPand {v}` | GND, CENTer | Sets or queries the vertical expansion type of math operation. (guide p. 230) |
| Math 1 | Wavetype | `:MATH1:WAVetype?` | `:MATH1:WAVetype {v}` | MAIN, ZOOM | Sets or queries the waveform type of math operation. (guide p. 231) |
| Math 2 | Wavetype | `:MATH2:WAVetype?` | `:MATH2:WAVetype {v}` | MAIN, ZOOM | Sets or queries the waveform type of math operation. (guide p. 231) |
| Math 3 | Wavetype | `:MATH3:WAVetype?` | `:MATH3:WAVetype {v}` | MAIN, ZOOM | Sets or queries the waveform type of math operation. (guide p. 231) |
| Math 4 | Wavetype | `:MATH4:WAVetype?` | `:MATH4:WAVetype {v}` | MAIN, ZOOM | Sets or queries the waveform type of math operation. (guide p. 231) |
| Math 1 · FFT | Source | `:MATH1:FFT:SOURce?` | `:MATH1:FFT:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of FFT operation. (guide p. 231) |
| Math 2 · FFT | Source | `:MATH2:FFT:SOURce?` | `:MATH2:FFT:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of FFT operation. (guide p. 231) |
| Math 3 · FFT | Source | `:MATH3:FFT:SOURce?` | `:MATH3:FFT:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of FFT operation. (guide p. 231) |
| Math 4 · FFT | Source | `:MATH4:FFT:SOURce?` | `:MATH4:FFT:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of FFT operation. (guide p. 231) |
| Math 1 · FFT | Window | `:MATH1:FFT:WINDow?` | `:MATH1:FFT:WINDow {v}` | RECTangle, BLACkman, HANNing, HAMMing, FLATtop, TRIangle | Sets or queries the window function of FFT operation. (guide p. 232) |
| Math 2 · FFT | Window | `:MATH2:FFT:WINDow?` | `:MATH2:FFT:WINDow {v}` | RECTangle, BLACkman, HANNing, HAMMing, FLATtop, TRIangle | Sets or queries the window function of FFT operation. (guide p. 232) |
| Math 3 · FFT | Window | `:MATH3:FFT:WINDow?` | `:MATH3:FFT:WINDow {v}` | RECTangle, BLACkman, HANNing, HAMMing, FLATtop, TRIangle | Sets or queries the window function of FFT operation. (guide p. 232) |
| Math 4 · FFT | Window | `:MATH4:FFT:WINDow?` | `:MATH4:FFT:WINDow {v}` | RECTangle, BLACkman, HANNing, HAMMing, FLATtop, TRIangle | Sets or queries the window function of FFT operation. (guide p. 232) |
| Math 1 · FFT | Unit | `:MATH1:FFT:UNIT?` | `:MATH1:FFT:UNIT {v}` | VRMS, DB | Sets or queries the vertical unit of FFT operation results. (guide p. 233) |
| Math 2 · FFT | Unit | `:MATH2:FFT:UNIT?` | `:MATH2:FFT:UNIT {v}` | VRMS, DB | Sets or queries the vertical unit of FFT operation results. (guide p. 233) |
| Math 3 · FFT | Unit | `:MATH3:FFT:UNIT?` | `:MATH3:FFT:UNIT {v}` | VRMS, DB | Sets or queries the vertical unit of FFT operation results. (guide p. 233) |
| Math 4 · FFT | Unit | `:MATH4:FFT:UNIT?` | `:MATH4:FFT:UNIT {v}` | VRMS, DB | Sets or queries the vertical unit of FFT operation results. (guide p. 233) |
| Math 1 · FFT | Scale | `:MATH1:FFT:SCALe?` | `:MATH1:FFT:SCALe {v}` |  | Sets or queries the vertical unit of FFT operation results. (guide p. 234) |
| Math 2 · FFT | Scale | `:MATH2:FFT:SCALe?` | `:MATH2:FFT:SCALe {v}` |  | Sets or queries the vertical unit of FFT operation results. (guide p. 234) |
| Math 3 · FFT | Scale | `:MATH3:FFT:SCALe?` | `:MATH3:FFT:SCALe {v}` |  | Sets or queries the vertical unit of FFT operation results. (guide p. 234) |
| Math 4 · FFT | Scale | `:MATH4:FFT:SCALe?` | `:MATH4:FFT:SCALe {v}` |  | Sets or queries the vertical unit of FFT operation results. (guide p. 234) |
| Math 1 · FFT | Offset | `:MATH1:FFT:OFFSet?` | `:MATH1:FFT:OFFSet {v}` |  | Sets or queries the vertical offset of FFT operation results. (guide p. 235) |
| Math 2 · FFT | Offset | `:MATH2:FFT:OFFSet?` | `:MATH2:FFT:OFFSet {v}` |  | Sets or queries the vertical offset of FFT operation results. (guide p. 235) |
| Math 3 · FFT | Offset | `:MATH3:FFT:OFFSet?` | `:MATH3:FFT:OFFSet {v}` |  | Sets or queries the vertical offset of FFT operation results. (guide p. 235) |
| Math 4 · FFT | Offset | `:MATH4:FFT:OFFSet?` | `:MATH4:FFT:OFFSet {v}` |  | Sets or queries the vertical offset of FFT operation results. (guide p. 235) |
| Math 1 · FFT | Hscale | `:MATH1:FFT:HSCale?` | `:MATH1:FFT:HSCale {v}` |  | Sets or queries the frequency range of FFT operation results. The default unit is Hz. (guide p. 235) |
| Math 2 · FFT | Hscale | `:MATH2:FFT:HSCale?` | `:MATH2:FFT:HSCale {v}` |  | Sets or queries the frequency range of FFT operation results. The default unit is Hz. (guide p. 235) |
| Math 3 · FFT | Hscale | `:MATH3:FFT:HSCale?` | `:MATH3:FFT:HSCale {v}` |  | Sets or queries the frequency range of FFT operation results. The default unit is Hz. (guide p. 235) |
| Math 4 · FFT | Hscale | `:MATH4:FFT:HSCale?` | `:MATH4:FFT:HSCale {v}` |  | Sets or queries the frequency range of FFT operation results. The default unit is Hz. (guide p. 235) |
| Math 1 · FFT | Hcenter | `:MATH1:FFT:HCENter?` | `:MATH1:FFT:HCENter {v}` |  | Sets or queries the center frequency of FFT operation results, that is, the frequency relative to the horizontal center of the screen. (guid |
| Math 2 · FFT | Hcenter | `:MATH2:FFT:HCENter?` | `:MATH2:FFT:HCENter {v}` |  | Sets or queries the center frequency of FFT operation results, that is, the frequency relative to the horizontal center of the screen. (guid |
| Math 3 · FFT | Hcenter | `:MATH3:FFT:HCENter?` | `:MATH3:FFT:HCENter {v}` |  | Sets or queries the center frequency of FFT operation results, that is, the frequency relative to the horizontal center of the screen. (guid |
| Math 4 · FFT | Hcenter | `:MATH4:FFT:HCENter?` | `:MATH4:FFT:HCENter {v}` |  | Sets or queries the center frequency of FFT operation results, that is, the frequency relative to the horizontal center of the screen. (guid |
| Math 1 · FFT · Frequency | Start | `:MATH1:FFT:FREQuency:STARt?` | `:MATH1:FFT:FREQuency:STARt {v}` |  | Sets or queries the start frequency of FFT operation results. (guide p. 237) |
| Math 2 · FFT · Frequency | Start | `:MATH2:FFT:FREQuency:STARt?` | `:MATH2:FFT:FREQuency:STARt {v}` |  | Sets or queries the start frequency of FFT operation results. (guide p. 237) |
| Math 3 · FFT · Frequency | Start | `:MATH3:FFT:FREQuency:STARt?` | `:MATH3:FFT:FREQuency:STARt {v}` |  | Sets or queries the start frequency of FFT operation results. (guide p. 237) |
| Math 4 · FFT · Frequency | Start | `:MATH4:FFT:FREQuency:STARt?` | `:MATH4:FFT:FREQuency:STARt {v}` |  | Sets or queries the start frequency of FFT operation results. (guide p. 237) |
| Math 1 · FFT · Frequency | End | `:MATH1:FFT:FREQuency:END?` | `:MATH1:FFT:FREQuency:END {v}` |  | Sets or queries the stop frequency of FFT operation results. (guide p. 237) |
| Math 2 · FFT · Frequency | End | `:MATH2:FFT:FREQuency:END?` | `:MATH2:FFT:FREQuency:END {v}` |  | Sets or queries the stop frequency of FFT operation results. (guide p. 237) |
| Math 3 · FFT · Frequency | End | `:MATH3:FFT:FREQuency:END?` | `:MATH3:FFT:FREQuency:END {v}` |  | Sets or queries the stop frequency of FFT operation results. (guide p. 237) |
| Math 4 · FFT · Frequency | End | `:MATH4:FFT:FREQuency:END?` | `:MATH4:FFT:FREQuency:END {v}` |  | Sets or queries the stop frequency of FFT operation results. (guide p. 237) |
| Math 1 · FFT · Search | Enable | `:MATH1:FFT:SEARch:ENABle?` | `:MATH1:FFT:SEARch:ENABle {v}` |  | Enables or disables the FFT peak search; or queries the on/off status of the FFT peak search function. (guide p. 238) |
| Math 2 · FFT · Search | Enable | `:MATH2:FFT:SEARch:ENABle?` | `:MATH2:FFT:SEARch:ENABle {v}` |  | Enables or disables the FFT peak search; or queries the on/off status of the FFT peak search function. (guide p. 238) |
| Math 3 · FFT · Search | Enable | `:MATH3:FFT:SEARch:ENABle?` | `:MATH3:FFT:SEARch:ENABle {v}` |  | Enables or disables the FFT peak search; or queries the on/off status of the FFT peak search function. (guide p. 238) |
| Math 4 · FFT · Search | Enable | `:MATH4:FFT:SEARch:ENABle?` | `:MATH4:FFT:SEARch:ENABle {v}` |  | Enables or disables the FFT peak search; or queries the on/off status of the FFT peak search function. (guide p. 238) |
| Math 1 · FFT · Search | Num | `:MATH1:FFT:SEARch:NUM?` | `:MATH1:FFT:SEARch:NUM {v}` |  | Sets or queries the maximum number of the FFT peak search. (guide p. 239) |
| Math 2 · FFT · Search | Num | `:MATH2:FFT:SEARch:NUM?` | `:MATH2:FFT:SEARch:NUM {v}` |  | Sets or queries the maximum number of the FFT peak search. (guide p. 239) |
| Math 3 · FFT · Search | Num | `:MATH3:FFT:SEARch:NUM?` | `:MATH3:FFT:SEARch:NUM {v}` |  | Sets or queries the maximum number of the FFT peak search. (guide p. 239) |
| Math 4 · FFT · Search | Num | `:MATH4:FFT:SEARch:NUM?` | `:MATH4:FFT:SEARch:NUM {v}` |  | Sets or queries the maximum number of the FFT peak search. (guide p. 239) |
| Math 1 · FFT · Search | Threshold | `:MATH1:FFT:SEARch:THReshold?` | `:MATH1:FFT:SEARch:THReshold {v}` |  | Sets or queries the threshold of the FFT peak search. (guide p. 239) |
| Math 2 · FFT · Search | Threshold | `:MATH2:FFT:SEARch:THReshold?` | `:MATH2:FFT:SEARch:THReshold {v}` |  | Sets or queries the threshold of the FFT peak search. (guide p. 239) |
| Math 3 · FFT · Search | Threshold | `:MATH3:FFT:SEARch:THReshold?` | `:MATH3:FFT:SEARch:THReshold {v}` |  | Sets or queries the threshold of the FFT peak search. (guide p. 239) |
| Math 4 · FFT · Search | Threshold | `:MATH4:FFT:SEARch:THReshold?` | `:MATH4:FFT:SEARch:THReshold {v}` |  | Sets or queries the threshold of the FFT peak search. (guide p. 239) |
| Math 1 · FFT · Search | Excursion | `:MATH1:FFT:SEARch:EXCursion?` | `:MATH1:FFT:SEARch:EXCursion {v}` |  | Sets or queries the excursion of the FFT peak search. (guide p. 240) |
| Math 2 · FFT · Search | Excursion | `:MATH2:FFT:SEARch:EXCursion?` | `:MATH2:FFT:SEARch:EXCursion {v}` |  | Sets or queries the excursion of the FFT peak search. (guide p. 240) |
| Math 3 · FFT · Search | Excursion | `:MATH3:FFT:SEARch:EXCursion?` | `:MATH3:FFT:SEARch:EXCursion {v}` |  | Sets or queries the excursion of the FFT peak search. (guide p. 240) |
| Math 4 · FFT · Search | Excursion | `:MATH4:FFT:SEARch:EXCursion?` | `:MATH4:FFT:SEARch:EXCursion {v}` |  | Sets or queries the excursion of the FFT peak search. (guide p. 240) |
| Math 1 · FFT · Search | Order | `:MATH1:FFT:SEARch:ORDer?` | `:MATH1:FFT:SEARch:ORDer {v}` | AMPorder, FREQorder | Sets or queries the sequence of the FFT peak search results. (guide p. 241) |
| Math 2 · FFT · Search | Order | `:MATH2:FFT:SEARch:ORDer?` | `:MATH2:FFT:SEARch:ORDer {v}` | AMPorder, FREQorder | Sets or queries the sequence of the FFT peak search results. (guide p. 241) |
| Math 3 · FFT · Search | Order | `:MATH3:FFT:SEARch:ORDer?` | `:MATH3:FFT:SEARch:ORDer {v}` | AMPorder, FREQorder | Sets or queries the sequence of the FFT peak search results. (guide p. 241) |
| Math 4 · FFT · Search | Order | `:MATH4:FFT:SEARch:ORDer?` | `:MATH4:FFT:SEARch:ORDer {v}` | AMPorder, FREQorder | Sets or queries the sequence of the FFT peak search results. (guide p. 241) |
| Math 1 · Filter | Type | `:MATH1:FILTer:TYPE?` | `:MATH1:FILTer:TYPE {v}` | LPASs, HPASs, BPASs, BSTop | Sets or queries the filter type. (guide p. 242) |
| Math 2 · Filter | Type | `:MATH2:FILTer:TYPE?` | `:MATH2:FILTer:TYPE {v}` | LPASs, HPASs, BPASs, BSTop | Sets or queries the filter type. (guide p. 242) |
| Math 3 · Filter | Type | `:MATH3:FILTer:TYPE?` | `:MATH3:FILTer:TYPE {v}` | LPASs, HPASs, BPASs, BSTop | Sets or queries the filter type. (guide p. 242) |
| Math 4 · Filter | Type | `:MATH4:FILTer:TYPE?` | `:MATH4:FILTer:TYPE {v}` | LPASs, HPASs, BPASs, BSTop | Sets or queries the filter type. (guide p. 242) |
| Math 1 · Filter | W1 | `:MATH1:FILTer:W1?` | `:MATH1:FILTer:W1 {v}` |  | Sets or queries the cut-off frequency of Low Pass Filter/High Pass Filter; or the cut-off frequency 1 of Band Pass Filter/Band Stop Filter.  |
| Math 2 · Filter | W1 | `:MATH2:FILTer:W1?` | `:MATH2:FILTer:W1 {v}` |  | Sets or queries the cut-off frequency of Low Pass Filter/High Pass Filter; or the cut-off frequency 1 of Band Pass Filter/Band Stop Filter.  |
| Math 3 · Filter | W1 | `:MATH3:FILTer:W1?` | `:MATH3:FILTer:W1 {v}` |  | Sets or queries the cut-off frequency of Low Pass Filter/High Pass Filter; or the cut-off frequency 1 of Band Pass Filter/Band Stop Filter.  |
| Math 4 · Filter | W1 | `:MATH4:FILTer:W1?` | `:MATH4:FILTer:W1 {v}` |  | Sets or queries the cut-off frequency of Low Pass Filter/High Pass Filter; or the cut-off frequency 1 of Band Pass Filter/Band Stop Filter.  |
| Math 1 · Filter | W2 | `:MATH1:FILTer:W2?` | `:MATH1:FILTer:W2 {v}` |  | Sets or queries the cut-off frequency 2 of Band Pass Filter/Band Stop Filter. The default unit is Hz. (guide p. 244) |
| Math 2 · Filter | W2 | `:MATH2:FILTer:W2?` | `:MATH2:FILTer:W2 {v}` |  | Sets or queries the cut-off frequency 2 of Band Pass Filter/Band Stop Filter. The default unit is Hz. (guide p. 244) |
| Math 3 · Filter | W2 | `:MATH3:FILTer:W2?` | `:MATH3:FILTer:W2 {v}` |  | Sets or queries the cut-off frequency 2 of Band Pass Filter/Band Stop Filter. The default unit is Hz. (guide p. 244) |
| Math 4 · Filter | W2 | `:MATH4:FILTer:W2?` | `:MATH4:FILTer:W2 {v}` |  | Sets or queries the cut-off frequency 2 of Band Pass Filter/Band Stop Filter. The default unit is Hz. (guide p. 244) |
| Math 1 | Sensitivity | `:MATH1:SENSitivity?` | `:MATH1:SENSitivity {v}` |  | Sets or queries the sensitivity of the logic operation. The default unit is div. (guide p. 245) |
| Math 2 | Sensitivity | `:MATH2:SENSitivity?` | `:MATH2:SENSitivity {v}` |  | Sets or queries the sensitivity of the logic operation. The default unit is div. (guide p. 245) |
| Math 3 | Sensitivity | `:MATH3:SENSitivity?` | `:MATH3:SENSitivity {v}` |  | Sets or queries the sensitivity of the logic operation. The default unit is div. (guide p. 245) |
| Math 4 | Sensitivity | `:MATH4:SENSitivity?` | `:MATH4:SENSitivity {v}` |  | Sets or queries the sensitivity of the logic operation. The default unit is div. (guide p. 245) |
| Math 1 | Distance | `:MATH1:DISTance?` | `:MATH1:DISTance {v}` |  | Sets or queries the smoothing window width of differential operation. (guide p. 245) |
| Math 2 | Distance | `:MATH2:DISTance?` | `:MATH2:DISTance {v}` |  | Sets or queries the smoothing window width of differential operation. (guide p. 245) |
| Math 3 | Distance | `:MATH3:DISTance?` | `:MATH3:DISTance {v}` |  | Sets or queries the smoothing window width of differential operation. (guide p. 245) |
| Math 4 | Distance | `:MATH4:DISTance?` | `:MATH4:DISTance {v}` |  | Sets or queries the smoothing window width of differential operation. (guide p. 245) |
| Math 1 | Threshold1 | `:MATH1:THReshold1?` | `:MATH1:THReshold1 {v}` |  | Sets or queries threshold level of Analog Channel 1 in the logic operation. The default unit is V. (guide p. 246) |
| Math 2 | Threshold1 | `:MATH2:THReshold1?` | `:MATH2:THReshold1 {v}` |  | Sets or queries threshold level of Analog Channel 1 in the logic operation. The default unit is V. (guide p. 246) |
| Math 3 | Threshold1 | `:MATH3:THReshold1?` | `:MATH3:THReshold1 {v}` |  | Sets or queries threshold level of Analog Channel 1 in the logic operation. The default unit is V. (guide p. 246) |
| Math 4 | Threshold1 | `:MATH4:THReshold1?` | `:MATH4:THReshold1 {v}` |  | Sets or queries threshold level of Analog Channel 1 in the logic operation. The default unit is V. (guide p. 246) |
| Math 1 | Threshold2 | `:MATH1:THReshold2?` | `:MATH1:THReshold2 {v}` |  | Sets or queries threshold level of Analog Channel 2 in the logic operation. The default unit is V. (guide p. 247) |
| Math 2 | Threshold2 | `:MATH2:THReshold2?` | `:MATH2:THReshold2 {v}` |  | Sets or queries threshold level of Analog Channel 2 in the logic operation. The default unit is V. (guide p. 247) |
| Math 3 | Threshold2 | `:MATH3:THReshold2?` | `:MATH3:THReshold2 {v}` |  | Sets or queries threshold level of Analog Channel 2 in the logic operation. The default unit is V. (guide p. 247) |
| Math 4 | Threshold2 | `:MATH4:THReshold2?` | `:MATH4:THReshold2 {v}` |  | Sets or queries threshold level of Analog Channel 2 in the logic operation. The default unit is V. (guide p. 247) |
| Math 1 | Threshold3 | `:MATH1:THReshold3?` | `:MATH1:THReshold3 {v}` |  | Sets or queries threshold level of Analog Channel 3 in the logic operation. The default unit is V. (guide p. 248) |
| Math 2 | Threshold3 | `:MATH2:THReshold3?` | `:MATH2:THReshold3 {v}` |  | Sets or queries threshold level of Analog Channel 3 in the logic operation. The default unit is V. (guide p. 248) |
| Math 3 | Threshold3 | `:MATH3:THReshold3?` | `:MATH3:THReshold3 {v}` |  | Sets or queries threshold level of Analog Channel 3 in the logic operation. The default unit is V. (guide p. 248) |
| Math 4 | Threshold3 | `:MATH4:THReshold3?` | `:MATH4:THReshold3 {v}` |  | Sets or queries threshold level of Analog Channel 3 in the logic operation. The default unit is V. (guide p. 248) |
| Math 1 | Threshold4 | `:MATH1:THReshold4?` | `:MATH1:THReshold4 {v}` |  | Sets or queries threshold level of Analog Channel 4 in the logic operation. The default unit is V. (guide p. 249) |
| Math 2 | Threshold4 | `:MATH2:THReshold4?` | `:MATH2:THReshold4 {v}` |  | Sets or queries threshold level of Analog Channel 4 in the logic operation. The default unit is V. (guide p. 249) |
| Math 3 | Threshold4 | `:MATH3:THReshold4?` | `:MATH3:THReshold4 {v}` |  | Sets or queries threshold level of Analog Channel 4 in the logic operation. The default unit is V. (guide p. 249) |
| Math 4 | Threshold4 | `:MATH4:THReshold4?` | `:MATH4:THReshold4 {v}` |  | Sets or queries threshold level of Analog Channel 4 in the logic operation. The default unit is V. (guide p. 249) |
| Math 1 · Label | Show | `:MATH1:LABel:SHOW?` | `:MATH1:LABel:SHOW {v}` |  | Sets or queries whether to display the waveform label of the specified operation. (guide p. 250) |
| Math 2 · Label | Show | `:MATH2:LABel:SHOW?` | `:MATH2:LABel:SHOW {v}` |  | Sets or queries whether to display the waveform label of the specified operation. (guide p. 250) |
| Math 3 · Label | Show | `:MATH3:LABel:SHOW?` | `:MATH3:LABel:SHOW {v}` |  | Sets or queries whether to display the waveform label of the specified operation. (guide p. 250) |
| Math 4 · Label | Show | `:MATH4:LABel:SHOW?` | `:MATH4:LABel:SHOW {v}` |  | Sets or queries whether to display the waveform label of the specified operation. (guide p. 250) |
| Measure | Source | `:MEASure:SOURce?` | `:MEASure:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, … | Sets or queries the channel source of the current measurement parameter. (guide p. 257) |
| Measure | Amsource | `:MEASure:AMSource?` | `:MEASure:AMSource {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, OFF | Sets the source and displays all measurement values of the set source; or queries the channel source(s) of the all measurement function. (gu |
| Measure · Statistic | Count | `:MEASure:STATistic:COUNt?` | `:MEASure:STATistic:COUNt {v}` |  | Sets or queries the statistics count. (guide p. 261) |
| Measure · Statistic | Display | `:MEASure:STATistic:DISPlay?` | `:MEASure:STATistic:DISPlay {v}` |  | Enables or disables the statistical function; or queries the status of the statistical function. (guide p. 262) |
| Measure · Setup | Max | `:MEASure:SETup:MAX?` | `:MEASure:SETup:MAX {v}` |  | Sets or queries the threshold level upper limit of the analog channel in auto measurement. (guide p. 264) |
| Measure · Setup | Mid | `:MEASure:SETup:MID?` | `:MEASure:SETup:MID {v}` |  | Sets or queries the threshold level middle value of the analog channel in auto measurement. (guide p. 265) |
| Measure · Setup | Min | `:MEASure:SETup:MIN?` | `:MEASure:SETup:MIN {v}` |  | Sets or queries the threshold level lower limit of the analog channel in auto measurement. (guide p. 266) |
| Measure · Setup | Psa | `:MEASure:SETup:PSA?` | `:MEASure:SETup:PSA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, … | Sets or queries Source A in the phase or delay measurement. (guide p. 267) |
| Measure · Setup | Psb | `:MEASure:SETup:PSB?` | `:MEASure:SETup:PSB {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, … | Sets or queries Source B in the phase or delay measurement. (guide p. 268) |
| Measure · Setup | Dsa | `:MEASure:SETup:DSA?` | `:MEASure:SETup:DSA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, … | Sets or queries Source A in the phase or delay measurement. (guide p. 269) |
| Measure · Threshold | Source | `:MEASure:THReshold:SOURce?` | `:MEASure:THReshold:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, MATH2, MATH3, MATH4 | Sets or queries the threshold source. (guide p. 271) |
| Measure · Threshold | Type | `:MEASure:THReshold:TYPE?` | `:MEASure:THReshold:TYPE {v}` | PERCent, ABSolute | Sets or queries the measurement threshold type. (guide p. 272) |
| Measure | Area | `:MEASure:AREA?` | `:MEASure:AREA {v}` | MAIN, ZOOM, CURSor | Sets or queries the type of the measurement range. (guide p. 273) |
| Measure · Cregion | Cbx | `:MEASure:CREGion:CBX?` | `:MEASure:CREGion:CBX {v}` |  | Sets or queries the horizontal position of Cursor B when the measurement range is the "cursor region".The default unit s. (guide p. 273) |
| Measure · Cregion | Cax | `:MEASure:CREGion:CAX?` | `:MEASure:CREGion:CAX {v}` |  | Sets or queries the horizontal position of Cursor A when the measurement range is the "cursor region".The default unit s. (guide p. 274) |
| Measure | Indicator | `:MEASure:INDicator?` | `:MEASure:INDicator {v}` |  | Sets or queries the on/off status of the measurement auto cursor. (guide p. 275) |
| Measure · Counter | Enable | `:MEASure:COUNter:ENABle?` | `:MEASure:COUNter:ENABle {v}` |  | Sets or queries the on/off status of the frequency counter. (guide p. 276) |
| Measure · Counter | Source | `:MEASure:COUNter:SOURce?` | `:MEASure:COUNter:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, EXT | Sets or queries the measurement source for the frequency counter. (guide p. 276) |
| Measure · Amp | Type | `:MEASure:AMP:TYPE?` | `:MEASure:AMP:TYPE {v}` | AUTO, MANual | Sets or queries the amplitude method. (guide p. 278) |
| Measure · Amp · Manual | Top | `:MEASure:AMP:MANual:TOP?` | `:MEASure:AMP:MANual:TOP {v}` | HISTogram, MAXMin | Sets or queries the amplitude top value type for the manual amplitude method. (guide p. 278) |
| Measure · Amp · Manual | Base | `:MEASure:AMP:MANual:BASE?` | `:MEASure:AMP:MANual:BASE {v}` | HISTogram, MAXMin | Sets or queries the amplitude base value type for the manual amplitude method. (guide p. 279) |
| Measure | Category | `:MEASure:CATegory?` | `:MEASure:CATegory {v}` | VERTical, HORizontal, OTHer | Sets or queries the measurement type. (guide p. 279) |
| Power | Type | `:POWer:TYPE?` | `:POWer:TYPE {v}` | QUALity, RIPPle | Sets or queries the power analysis type. (guide p. 280) |
| Power · Current | Source | `:POWer:CURRent:SOURce?` | `:POWer:CURRent:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the current source of the power quality. (guide p. 281) |
| Power · Voltage | Source | `:POWer:VOLTage:SOURce?` | `:POWer:VOLTage:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the voltage source of the power quality. (guide p. 282) |
| Power · Reflevel | Method | `:POWer:REFLevel:METHod?` | `:POWer:REFLevel:METHod {v}` | ABSolute, PERCent | Sets or queries the reference level type of power quality. (guide p. 282) |
| Power · Reflevel · Absolute | High | `:POWer:REFLevel:ABSolute:HIGH?` | `:POWer:REFLevel:ABSolute:HIGH {v}` |  | Sets or queries the upper limit of the absolute value of the reference level of the power quality. (guide p. 283) |
| Power · Reflevel · Absolute | Low | `:POWer:REFLevel:ABSolute:LOW?` | `:POWer:REFLevel:ABSolute:LOW {v}` |  | Sets or queries the lower limit of the absolute value of the reference level of the power quality. (guide p. 284) |
| Power · Reflevel · Absolute | Mid | `:POWer:REFLevel:ABSolute:MID?` | `:POWer:REFLevel:ABSolute:MID {v}` |  | Sets or queries the middle absolute value of the reference level of power quality. (guide p. 284) |
| Power · Reflevel · Percent | High | `:POWer:REFLevel:PERCent:HIGH?` | `:POWer:REFLevel:PERCent:HIGH {v}` |  | Sets or queries the reference level percentage upper limit of power quality. (guide p. 285) |
| Power · Reflevel · Percent | Low | `:POWer:REFLevel:PERCent:LOW?` | `:POWer:REFLevel:PERCent:LOW {v}` |  | Sets or queries the reference level percentage lower limit of power quality. (guide p. 285) |
| Power · Reflevel · Percent | Mid | `:POWer:REFLevel:PERCent:MID?` | `:POWer:REFLevel:PERCent:MID {v}` |  | Sets or queries the middle percentage value of the reference level of power quality. (guide p. 286) |
| Power · Quality | Display | `:POWer:QUALity:DISPlay?` | `:POWer:QUALity:DISPlay {v}` |  | Sets or queries the display status of the power quality analysis results. (guide p. 287) |
| Power · Quality · Freq | Reference | `:POWer:QUALity:FREQ:REFerence?` | `:POWer:QUALity:FREQ:REFerence {v}` | VOLTage, CURRent | Sets or queries the frequency reference source of power quality. (guide p. 287) |
| Power · Ripple | Source | `:POWer:RIPPle:SOURce?` | `:POWer:RIPPle:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the ripple signal source. (guide p. 288) |
| Power · Ripple | Display | `:POWer:RIPPle:DISPlay?` | `:POWer:RIPPle:DISPlay {v}` |  | Sets or queries the on/off status of the display of the ripple analysis result. (guide p. 289) |
| Power · Ripple · Statistics | Count | `:POWer:RIPPle:STATistics:COUNt?` | `:POWer:RIPPle:STATistics:COUNt {v}` |  | Sets or queries the statistics count of the ripple analysis function. (guide p. 291) |
| Power · Quality · Statistics | Count | `:POWer:QUALity:STATistics:COUNt?` | `:POWer:QUALity:STATistics:COUNt {v}` |  | Sets or queries the power analysis statistics count. (guide p. 291) |
| Record · Wrecord | Enable | `:RECord:WRECord:ENABle?` | `:RECord:WRECord:ENABle {v}` |  | Enables or disables the waveform recording function; or queries the on/off status of the waveform recording function. (guide p. 293) |
| Record | Enable | `:RECord:ENABle?` | `:RECord:ENABle {v}` |  | Enables or disables the waveform recording function; or queries the on/off status of the waveform recording function. (guide p. 294) |
| Record · Wrecord | Operate | `:RECord:WRECord:OPERate?` | `:RECord:WRECord:OPERate {v}` | RUN, STOP | Sets to start the waveform recording, or queries whether the waveform recording starts or stops. (guide p. 294) |
| Record | Start | `:RECord:STARt?` | `:RECord:STARt {v}` |  | Sets to start the waveform recording, or queries whether the waveform recording starts or stops. (guide p. 295) |
| Record · Wrecord | Frames | `:RECord:WRECord:FRAMes?` | `:RECord:WRECord:FRAMes {v}` |  | Sets or queries the number of frames for waveform recording. (guide p. 295) |
| Record | Frames | `:RECord:FRAMes?` | `:RECord:FRAMes {v}` |  | Sets or queries the number of frames for waveform recording. (guide p. 296) |
| Record · Wrecord | Finterval | `:RECord:WRECord:FINTerval?` | `:RECord:WRECord:FINTerval {v}` |  | Sets or queries the time interval between frames in waveform recording. (guide p. 298) |
| Record · Wrecord | Prompt | `:RECord:WRECord:PROMpt?` | `:RECord:WRECord:PROMpt {v}` |  | Sets or queries the on/off status of the beeper when the recording is completed. (guide p. 298) |
| Record · Wreplay | Fcurrent | `:RECord:WREPlay:FCURrent?` | `:RECord:WREPlay:FCURrent {v}` |  | Sets or queries the current frame in waveform playing. (guide p. 299) |
| Record | Current | `:RECord:CURRent?` | `:RECord:CURRent {v}` |  | Sets or queries the current frame in waveform playing. (guide p. 299) |
| Record · Wreplay | Fstart | `:RECord:WREPlay:FSTart?` | `:RECord:WREPlay:FSTart {v}` |  | Sets or queries the start frame in waveform playback. (guide p. 300) |
| Record · Wreplay | Fend | `:RECord:WREPlay:FEND?` | `:RECord:WREPlay:FEND {v}` |  | Sets or queries the end frame in waveform playback. (guide p. 301) |
| Record · Wreplay | Finterval | `:RECord:WREPlay:FINTerval?` | `:RECord:WREPlay:FINTerval {v}` |  | Sets or queries the time interval between frames in waveform playback. (guide p. 302) |
| Record · Wreplay | Mode | `:RECord:WREPlay:MODE?` | `:RECord:WREPlay:MODE {v}` | REPeat, SINGle | Sets the waveform playback mode to Repeat or Single; queries the waveform playback mode. (guide p. 303) |
| Record · Wreplay | Direction | `:RECord:WREPlay:DIRection?` | `:RECord:WREPlay:DIRection {v}` | FORWard, BACKward | Sets or queries the playback direction in waveform playing. (guide p. 303) |
| Record · Wreplay | Operate | `:RECord:WREPlay:OPERate?` | `:RECord:WREPlay:OPERate {v}` | RUN, STOP | Enables or disables the waveform playing function; or queries the on/off status of the waveform playing function. (guide p. 304) |
| Record | Play | `:RECord:PLAY?` | `:RECord:PLAY {v}` |  | Enables or disables the waveform playing function; or queries the on/off status of the waveform playing function. (guide p. 304) |
| Reference · Label | Enable | `:REFerence:LABel:ENABle?` | `:REFerence:LABel:ENABle {v}` |  | Enables or disables the label display of all the reference channels; or queries the on/off label display status of all the reference channel |
| Search | State | `:SEARch:STATe?` | `:SEARch:STATe {v}` |  | Enables or disables the search function; or queries the on/off status of the search function. (guide p. 322) |
| Search | Mode | `:SEARch:MODE?` | `:SEARch:MODE {v}` | EDGE, PULSe | Sets the search type. (guide p. 323) |
| Search | Event | `:SEARch:EVENt?` | `:SEARch:EVENt {v}` |  | Sets to navigate a search event. (guide p. 323) |
| Search · Edge | Slope | `:SEARch:EDGE:SLOPe?` | `:SEARch:EDGE:SLOPe {v}` | POSitive, NEGative, EITHer | Sets or queries the edge for the "Edge" search type. (guide p. 324) |
| Search · Edge | Source | `:SEARch:EDGE:SOURce?` | `:SEARch:EDGE:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source for the "Edge" search type. (guide p. 325) |
| Search · Edge | Threshold | `:SEARch:EDGE:THReshold?` | `:SEARch:EDGE:THReshold {v}` |  | Sets or queries the threshold for the "Edge" search type. (guide p. 326) |
| Search · Pulse | Polarity | `:SEARch:PULSe:POLarity?` | `:SEARch:PULSe:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity for the "Pulse" search type. (guide p. 326) |
| Search · Pulse | Qualifier | `:SEARch:PULSe:QUALifier?` | `:SEARch:PULSe:QUALifier {v}` | GREater, LESS, GLESs | Sets or queries the search condition for the "Pulse" search type. (guide p. 327) |
| Search · Pulse | Source | `:SEARch:PULSe:SOURce?` | `:SEARch:PULSe:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source for the "Pulse" search type. (guide p. 328) |
| Search · Pulse | Uwidth | `:SEARch:PULSe:UWIDth?` | `:SEARch:PULSe:UWIDth {v}` |  | Sets or queries the upper limit of the pulse width for the "Pulse" search type. (guide p. 328) |
| Search · Pulse | Lwidth | `:SEARch:PULSe:LWIDth?` | `:SEARch:PULSe:LWIDth {v}` |  | Sets or queries the lower limit of the pulse width for the "Pulse" search type. (guide p. 329) |
| Search · Pulse | Threshold | `:SEARch:PULSe:THReshold?` | `:SEARch:PULSe:THReshold {v}` |  | Sets or queries the threshold for the "Pulse" search type. (guide p. 330) |
| Navigate | Enable | `:NAVigate:ENABle?` | `:NAVigate:ENABle {v}` |  | Sets or queries the on/off status of the Navigation function. (guide p. 330) |
| Navigate | Mode | `:NAVigate:MODE?` | `:NAVigate:MODE {v}` | TIME, SEARch | Sets or queries the navigation mode. (guide p. 331) |
| Navigate · Time | Speed | `:NAVigate:TIME:SPEed?` | `:NAVigate:TIME:SPEed {v}` | HIGH, NORMal, LOW | Sets the speed of playing the waveforms in time navigation mode. (guide p. 332) |
| Navigate · Time | Play | `:NAVigate:TIME:PLAY?` | `:NAVigate:TIME:PLAY {v}` |  | Sets or queries whether to play the waveforms in time navigation mode. (guide p. 332) |
| Output 1 | State | `:OUTPut1:STATe?` | `:OUTPut1:STATe {v}` |  | Enables or disables the output of the specified function/arbitrary waveform generator channel; or queries the output status of the specified |
| Output 2 | State | `:OUTPut2:STATe?` | `:OUTPut2:STATe {v}` |  | Enables or disables the output of the specified function/arbitrary waveform generator channel; or queries the output status of the specified |
| Output 1 | Load | `:OUTPut1:LOAD?` | `:OUTPut1:LOAD {v}` | 50, INFinity | Sets or queries the output impedance of the specified function/arbitrary waveform generator channel. (guide p. 338) |
| Output 2 | Load | `:OUTPut2:LOAD?` | `:OUTPut2:LOAD {v}` | 50, INFinity | Sets or queries the output impedance of the specified function/arbitrary waveform generator channel. (guide p. 338) |
| Source 1 | Function | `:SOURce1:FUNCtion?` | `:SOURce1:FUNCtion {v}` | SINusoid, SQUare, PULSe, RAMP, NOISe, ARB | Sets or queries the type of the basic waveform output from the specified function/ arbitrary waveform generator channel. (guide p. 338) |
| Source 2 | Function | `:SOURce2:FUNCtion?` | `:SOURce2:FUNCtion {v}` | SINusoid, SQUare, PULSe, RAMP, NOISe, ARB | Sets or queries the type of the basic waveform output from the specified function/ arbitrary waveform generator channel. (guide p. 338) |
| Source 1 · Function · Ramp | Symmetry | `:SOURce1:FUNCtion:RAMP:SYMMetry?` | `:SOURce1:FUNCtion:RAMP:SYMMetry {v}` |  | Sets or queries the symmetry of the Ramp waveform output from the specified function/arbitrary waveform generator channel. (guide p. 339) |
| Source 2 · Function · Ramp | Symmetry | `:SOURce2:FUNCtion:RAMP:SYMMetry?` | `:SOURce2:FUNCtion:RAMP:SYMMetry {v}` |  | Sets or queries the symmetry of the Ramp waveform output from the specified function/arbitrary waveform generator channel. (guide p. 339) |
| Source 1 · Function · Pulse | Dcycle | `:SOURce1:FUNCtion:PULSe:DCYCle?` | `:SOURce1:FUNCtion:PULSe:DCYCle {v}` |  | Sets or queries the duty cycle of the pulse output from the specified function/ arbitrary waveform generator channel, that is, the ratio of  |
| Source 2 · Function · Pulse | Dcycle | `:SOURce2:FUNCtion:PULSe:DCYCle?` | `:SOURce2:FUNCtion:PULSe:DCYCle {v}` |  | Sets or queries the duty cycle of the pulse output from the specified function/ arbitrary waveform generator channel, that is, the ratio of  |
| Source 1 · Function · Pulse · Transition | Trailing | `:SOURce1:FUNCtion:PULSe:TRANsition:TRAiling?` | `:SOURce1:FUNCtion:PULSe:TRANsition:TRAiling {v}` |  | Sets or queries the falling edge time of Pulse waveform output from the specified function/arbitrary waveform generator channel. By, the uni |
| Source 2 · Function · Pulse · Transition | Trailing | `:SOURce2:FUNCtion:PULSe:TRANsition:TRAiling?` | `:SOURce2:FUNCtion:PULSe:TRANsition:TRAiling {v}` |  | Sets or queries the falling edge time of Pulse waveform output from the specified function/arbitrary waveform generator channel. By, the uni |
| Source 1 · Function · Pulse · Transition | Leading | `:SOURce1:FUNCtion:PULSe:TRANsition:LEADing?` | `:SOURce1:FUNCtion:PULSe:TRANsition:LEADing {v}` |  | Sets or queries the rising edge time of Pulse waveform output from the specified function/arbitrary waveform generator channel. By, the unit |
| Source 2 · Function · Pulse · Transition | Leading | `:SOURce2:FUNCtion:PULSe:TRANsition:LEADing?` | `:SOURce2:FUNCtion:PULSe:TRANsition:LEADing {v}` |  | Sets or queries the rising edge time of Pulse waveform output from the specified function/arbitrary waveform generator channel. By, the unit |
| Source 1 · Function · Pulse | Width | `:SOURce1:FUNCtion:PULSe:WIDTh?` | `:SOURce1:FUNCtion:PULSe:WIDTh {v}` |  | Sets or queries the pulse width of the pulse waveform output from the specified function/arbitrary waveform generator channel. By, the unit  |
| Source 2 · Function · Pulse | Width | `:SOURce2:FUNCtion:PULSe:WIDTh?` | `:SOURce2:FUNCtion:PULSe:WIDTh {v}` |  | Sets or queries the pulse width of the pulse waveform output from the specified function/arbitrary waveform generator channel. By, the unit  |
| Source 1 · Function · Square | Dcycle | `:SOURce1:FUNCtion:SQUare:DCYCle?` | `:SOURce1:FUNCtion:SQUare:DCYCle {v}` |  | Sets or queries the duty cycle of the Square waveform output from the specified function/arbitrary waveform generator channel. (guide p. 344 |
| Source 2 · Function · Square | Dcycle | `:SOURce2:FUNCtion:SQUare:DCYCle?` | `:SOURce2:FUNCtion:SQUare:DCYCle {v}` |  | Sets or queries the duty cycle of the Square waveform output from the specified function/arbitrary waveform generator channel. (guide p. 344 |
| Source 1 · Function | Arbitrary | `:SOURce1:FUNCtion:ARBitrary?` | `:SOURce1:FUNCtion:ARBitrary {v}` | DC, SINC, EXPRISE, EXPFALL, ECG1, GAUSS, LORENTZ, HAVERSINE | Sets or queries the built-in arbitrary waveform type output from the specified function/arbitrary waveform generator channel. (guide p. 344) |
| Source 2 · Function | Arbitrary | `:SOURce2:FUNCtion:ARBitrary?` | `:SOURce2:FUNCtion:ARBitrary {v}` | DC, SINC, EXPRISE, EXPFALL, ECG1, GAUSS, LORENTZ, HAVERSINE | Sets or queries the built-in arbitrary waveform type output from the specified function/arbitrary waveform generator channel. (guide p. 344) |
| Source 1 | Voltage | `:SOURce1:VOLTage?` | `:SOURce1:VOLTage {v}` |  | Sets or queries the amplitude of the signal output from the specified function/ arbitrary waveform generator channel. By default, the unit i |
| Source 2 | Voltage | `:SOURce2:VOLTage?` | `:SOURce2:VOLTage {v}` |  | Sets or queries the amplitude of the signal output from the specified function/ arbitrary waveform generator channel. By default, the unit i |
| Source 1 · Voltage | Offset | `:SOURce1:VOLTage:OFFSet?` | `:SOURce1:VOLTage:OFFSet {v}` |  | Sets or queries the voltage offset of the basic waveform output from the specified function/arbitrary waveform generator channel. By default |
| Source 2 · Voltage | Offset | `:SOURce2:VOLTage:OFFSet?` | `:SOURce2:VOLTage:OFFSet {v}` |  | Sets or queries the voltage offset of the basic waveform output from the specified function/arbitrary waveform generator channel. By default |
| Source 1 · Voltage | High | `:SOURce1:VOLTage:HIGH?` | `:SOURce1:VOLTage:HIGH {v}` |  | Sets or queries the high level of the basic waveform output from the specified function/arbitrary waveform generator channel. By default, th |
| Source 2 · Voltage | High | `:SOURce2:VOLTage:HIGH?` | `:SOURce2:VOLTage:HIGH {v}` |  | Sets or queries the high level of the basic waveform output from the specified function/arbitrary waveform generator channel. By default, th |
| Source 1 · Voltage | Low | `:SOURce1:VOLTage:LOW?` | `:SOURce1:VOLTage:LOW {v}` |  | Sets or queries the low level of the basic waveform output from the specified function/arbitrary waveform generator channel. By default, the |
| Source 2 · Voltage | Low | `:SOURce2:VOLTage:LOW?` | `:SOURce2:VOLTage:LOW {v}` |  | Sets or queries the low level of the basic waveform output from the specified function/arbitrary waveform generator channel. By default, the |
| Source 1 | Frequency | `:SOURce1:FREQuency?` | `:SOURce1:FREQuency {v}` |  | Sets or queries the frequency of the basic waveform output from the specified function/arbitrary waveform generator channel. By default, the |
| Source 2 | Frequency | `:SOURce2:FREQuency?` | `:SOURce2:FREQuency {v}` |  | Sets or queries the frequency of the basic waveform output from the specified function/arbitrary waveform generator channel. By default, the |
| Source 1 · Period[ | Fixed] | `:SOURce1:PERiod[:FIXed]?` | `:SOURce1:PERiod[:FIXed] {v}` |  | Sets or queries the period of the basic waveform and built-in waveform output from the specified function/arbitrary waveform generator chann |
| Source 2 · Period[ | Fixed] | `:SOURce2:PERiod[:FIXed]?` | `:SOURce2:PERiod[:FIXed] {v}` |  | Sets or queries the period of the basic waveform and built-in waveform output from the specified function/arbitrary waveform generator chann |
| Source 1 | Phase | `:SOURce1:PHASe?` | `:SOURce1:PHASe {v}` |  | Sets or queries the start phase of the basic waveform output from the specified function/arbitrary waveform generator channel. (guide p. 350 |
| Source 2 | Phase | `:SOURce2:PHASe?` | `:SOURce2:PHASe {v}` |  | Sets or queries the start phase of the basic waveform output from the specified function/arbitrary waveform generator channel. (guide p. 350 |
| Source 1 · Am | State | `:SOURce1:AM:STATe?` | `:SOURce1:AM:STATe {v}` |  | Enables or disables the output of the AM modulation for the specified Function/ Arbitrary Waveform Generator channel; queries the on/off sta |
| Source 2 · Am | State | `:SOURce2:AM:STATe?` | `:SOURce2:AM:STATe {v}` |  | Enables or disables the output of the AM modulation for the specified Function/ Arbitrary Waveform Generator channel; queries the on/off sta |
| Source 1 · Am[ | Depth] | `:SOURce1:AM[:DEPTh]?` | `:SOURce1:AM[:DEPTh] {v}` |  | Sets or queries the AM depth of the specified function/arbitrary waveform generator channel. (guide p. 352) |
| Source 2 · Am[ | Depth] | `:SOURce2:AM[:DEPTh]?` | `:SOURce2:AM[:DEPTh] {v}` |  | Sets or queries the AM depth of the specified function/arbitrary waveform generator channel. (guide p. 352) |
| Source 1 · Am · Internal | Frequency | `:SOURce1:AM:INTernal:FREQuency?` | `:SOURce1:AM:INTernal:FREQuency {v}` |  | Sets or queries the AM modulation frequency of the specified function/arbitrary waveform generator channel. (guide p. 352) |
| Source 2 · Am · Internal | Frequency | `:SOURce2:AM:INTernal:FREQuency?` | `:SOURce2:AM:INTernal:FREQuency {v}` |  | Sets or queries the AM modulation frequency of the specified function/arbitrary waveform generator channel. (guide p. 352) |
| Source 1 · Am · Internal | Function | `:SOURce1:AM:INTernal:FUNCtion?` | `:SOURce1:AM:INTernal:FUNCtion {v}` | SINusoid, SQUare, TRIangle, UPRamp, DNRamp, NOISe | Sets or queries the AM modulation waveform of the specified function/arbitrary waveform generator channel. (guide p. 353) |
| Source 2 · Am · Internal | Function | `:SOURce2:AM:INTernal:FUNCtion?` | `:SOURce2:AM:INTernal:FUNCtion {v}` | SINusoid, SQUare, TRIangle, UPRamp, DNRamp, NOISe | Sets or queries the AM modulation waveform of the specified function/arbitrary waveform generator channel. (guide p. 353) |
| Source 1 · Am | Dssc | `:SOURce1:AM:DSSC?` | `:SOURce1:AM:DSSC {v}` |  | Sets or queries the on/off status of DSSC of the AM modulation for the specified function/arbitrary waveform generator channel. (guide p. 35 |
| Source 2 · Am | Dssc | `:SOURce2:AM:DSSC?` | `:SOURce2:AM:DSSC {v}` |  | Sets or queries the on/off status of DSSC of the AM modulation for the specified function/arbitrary waveform generator channel. (guide p. 35 |
| Source 1 · Fm | State | `:SOURce1:FM:STATe?` | `:SOURce1:FM:STATe {v}` |  | Enables or disables the output of the FM modulation for the specified Function/ Arbitrary Waveform Generator channel; queries the on/off sta |
| Source 2 · Fm | State | `:SOURce2:FM:STATe?` | `:SOURce2:FM:STATe {v}` |  | Enables or disables the output of the FM modulation for the specified Function/ Arbitrary Waveform Generator channel; queries the on/off sta |
| Source 1 · Pm | Deviation | `:SOURce1:PM:DEViation?` | `:SOURce1:PM:DEViation {v}` |  | Sets or queries the PM phase deviation of the specified function/arbitrary waveform generator channel. (guide p. 355) |
| Source 2 · Pm | Deviation | `:SOURce2:PM:DEViation?` | `:SOURce2:PM:DEViation {v}` |  | Sets or queries the PM phase deviation of the specified function/arbitrary waveform generator channel. (guide p. 355) |
| Source 1 · Fm · Internal | Frequency | `:SOURce1:FM:INTernal:FREQuency?` | `:SOURce1:FM:INTernal:FREQuency {v}` |  | Sets or queries the FM modulation frequency of the specified function/arbitrary waveform generator channel. (guide p. 356) |
| Source 2 · Fm · Internal | Frequency | `:SOURce2:FM:INTernal:FREQuency?` | `:SOURce2:FM:INTernal:FREQuency {v}` |  | Sets or queries the FM modulation frequency of the specified function/arbitrary waveform generator channel. (guide p. 356) |
| Source 1 · Fm · Internal | Function | `:SOURce1:FM:INTernal:FUNCtion?` | `:SOURce1:FM:INTernal:FUNCtion {v}` | SINusoid, SQUare, TRIangle, UPRamp, DNRamp, NOISe | Sets or queries the FM modulation waveform of the specified function/arbitrary waveform generator channel. (guide p. 357) |
| Source 2 · Fm · Internal | Function | `:SOURce2:FM:INTernal:FUNCtion?` | `:SOURce2:FM:INTernal:FUNCtion {v}` | SINusoid, SQUare, TRIangle, UPRamp, DNRamp, NOISe | Sets or queries the FM modulation waveform of the specified function/arbitrary waveform generator channel. (guide p. 357) |
| Source 1 · Pm | State | `:SOURce1:PM:STATe?` | `:SOURce1:PM:STATe {v}` |  | Enables or disables the output of the PM modulation for the specified Function/ Arbitrary Waveform Generator channel; queries the on/off sta |
| Source 2 · Pm | State | `:SOURce2:PM:STATe?` | `:SOURce2:PM:STATe {v}` |  | Enables or disables the output of the PM modulation for the specified Function/ Arbitrary Waveform Generator channel; queries the on/off sta |
| Source 1 · Pm · Internal | Frequency | `:SOURce1:PM:INTernal:FREQuency?` | `:SOURce1:PM:INTernal:FREQuency {v}` |  | Sets or queries the PM modulation frequency of the specified function/arbitrary waveform generator channel. (guide p. 359) |
| Source 2 · Pm · Internal | Frequency | `:SOURce2:PM:INTernal:FREQuency?` | `:SOURce2:PM:INTernal:FREQuency {v}` |  | Sets or queries the PM modulation frequency of the specified function/arbitrary waveform generator channel. (guide p. 359) |
| Source 1 · Pm · Internal | Function | `:SOURce1:PM:INTernal:FUNCtion?` | `:SOURce1:PM:INTernal:FUNCtion {v}` | SINusoid, SQUare, TRIangle, UPRamp, DNRamp, NOISe | Sets or queries the PM modulation waveform of the specified function/arbitrary waveform generator channel. (guide p. 360) |
| Source 2 · Pm · Internal | Function | `:SOURce2:PM:INTernal:FUNCtion?` | `:SOURce2:PM:INTernal:FUNCtion {v}` | SINusoid, SQUare, TRIangle, UPRamp, DNRamp, NOISe | Sets or queries the PM modulation waveform of the specified function/arbitrary waveform generator channel. (guide p. 360) |
| System | Aoutput | `:SYSTem:AOUTput?` | `:SYSTem:AOUTput {v}` | TOUT, PFAil | Sets or queries the type of the signal output from the rear-panel [AUX OUT] connector. (guide p. 361) |
| System | Beeper | `:SYSTem:BEEPer?` | `:SYSTem:BEEPer {v}` |  | Turns on or off the beeper or queries the on/off status of the beeper. (guide p. 361) |
| System | Rclock | `:SYSTem:RCLock?` | `:SYSTem:RCLock {v}` | OFF, COUTput, CINPut | Sets or queries the type of the 10M reference clock. (guide p. 363) |
| System | Gpib | `:SYSTem:GPIB?` | `:SYSTem:GPIB {v}` |  | Sets or queries the GPIB address. (guide p. 364) |
| System | Pon | `:SYSTem:PON?` | `:SYSTem:PON {v}` | LATest, DEFault | Sets or queries the configuration type recalled by the oscilloscope when it is powered on again after power-off. (guide p. 364) |
| System | Pstatus | `:SYSTem:PSTatus?` | `:SYSTem:PSTatus {v}` | DEFault, OPEN | Sets or queries the power status of the oscilloscope. (guide p. 365) |
| System | Locked | `:SYSTem:LOCKed?` | `:SYSTem:LOCKed {v}` |  | Enables or disables the front-panel key operation and touch screen operation; queries whether the front-panel key operation and touch screen |
| System | Autoscale | `:SYSTem:AUToscale?` | `:SYSTem:AUToscale {v}` |  | Enables or disables the function of the Auto menu; or queries the on/off status of the Auto menu. (guide p. 373) |
| System | Stime | `:SYSTem:STIMe?` | `:SYSTem:STIMe {v}` |  | Sets or queries whether to display the system time. (guide p. 374) |
| Timebase · Delay | Enable | `:TIMebase:DELay:ENABle?` | `:TIMebase:DELay:ENABle {v}` |  | Turns on or off the delayed sweep; or queries the on/off status of the delayed sweep. (guide p. 376) |
| Timebase · Delay | Offset | `:TIMebase:DELay:OFFSet?` | `:TIMebase:DELay:OFFSet {v}` |  | Sets or queries the offset of the delayed time base. (guide p. 377) |
| Timebase · Delay | Scale | `:TIMebase:DELay:SCALe?` | `:TIMebase:DELay:SCALe {v}` |  | Sets or queries the scale of the delayed time base. The default unit is s/div. (guide p. 378) |
| Timebase[ · Main][ | Offset] | `:TIMebase[:MAIN][:OFFSet]?` | `:TIMebase[:MAIN][:OFFSet] {v}` |  | Sets or queries the offset of the main time base. The default unit is s. (guide p. 378) |
| Timebase[ · Main] | Scale | `:TIMebase[:MAIN]:SCALe?` | `:TIMebase[:MAIN]:SCALe {v}` |  | Sets or queries the main time base scale. (guide p. 379) |
| Timebase | Mode | `:TIMebase:MODE?` | `:TIMebase:MODE {v}` | MAIN, XY, ROLL | Sets or queries the horizontal time base mode. (guide p. 380) |
| Timebase · Hreference | Mode | `:TIMebase:HREFerence:MODE?` | `:TIMebase:HREFerence:MODE {v}` | CENTer, LB, RB, TRIG, USER | Sets or queries the horizontal reference mode. (guide p. 381) |
| Timebase · Hreference | Position | `:TIMebase:HREFerence:POSition?` | `:TIMebase:HREFerence:POSition {v}` |  | Sets or queries the user-defined reference position when the waveforms are expanded or compressed horizontally. (guide p. 382) |
| Timebase | Vernier | `:TIMebase:VERNier?` | `:TIMebase:VERNier {v}` |  | Enables or disables the fine adjustment function of the horizontal scale; or queries the on/off status of the fine adjustment function of th |
| Timebase | Roll | `:TIMebase:ROLL?` | `:TIMebase:ROLL {v}` |  | Sets or queries the status of the ROLL mode. (guide p. 384) |
| Timebase · Xy | Enable | `:TIMebase:XY:ENABle?` | `:TIMebase:XY:ENABle {v}` |  | Enables or disables the XY mode; or queries the on/off status of the XY mode. (guide p. 384) |
| Timebase · Xy | X | `:TIMebase:XY:X?` | `:TIMebase:XY:X {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source channel of X coordinate when the horizontal time base mode is XY. (guide p. 385) |
| Timebase · Xy | Y | `:TIMebase:XY:Y?` | `:TIMebase:XY:Y {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the Y coordinate when the horizontal time base mode is XY. (guide p. 386) |
| Timebase · Xy | Z | `:TIMebase:XY:Z?` | `:TIMebase:XY:Z {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4, NONE | Sets or queries Source Z in XY mode. (guide p. 386) |
| Timebase · Xy | Grid | `:TIMebase:XY:GRID?` | `:TIMebase:XY:GRID {v}` | FULL, HALF, NONE | Sets or queries the grid type of the XY display. (guide p. 387) |
| Trigger | Mode | `:TRIGger:MODE?` | `:TRIGger:MODE {v}` | EDGE, PULSe, SLOPe, VIDeo, PATTern, DURation, TIMeout, RUNT, WINDow, DELay, SETup, NEDGe, RS232, IIC, SPI, CAN, LIN, … | Sets or queries the trigger type. (guide p. 388) |
| Trigger | Coupling | `:TRIGger:COUPling?` | `:TRIGger:COUPling {v}` | AC, DC, LFReject, HFReject | Selects or queries the trigger coupling type. (guide p. 389) |
| Trigger | Sweep | `:TRIGger:SWEep?` | `:TRIGger:SWEep {v}` | AUTO, NORMal, SINGle | Sets or queries the trigger mode. (guide p. 390) |
| Trigger | Holdoff | `:TRIGger:HOLDoff?` | `:TRIGger:HOLDoff {v}` |  | Sets or queries the trigger holdoff time. The default unit is s. (guide p. 391) |
| Trigger | Nreject | `:TRIGger:NREJect?` | `:TRIGger:NREJect {v}` |  | Turns on or off noise rejection; or queries the on/off status of noise rejection. (guide p. 392) |
| Trigger · Edge | Source | `:TRIGger:EDGE:SOURce?` | `:TRIGger:EDGE:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, ACLine,… | Sets or queries the trigger source of Edge trigger. (guide p. 393) |
| Trigger · Edge | Slope | `:TRIGger:EDGE:SLOPe?` | `:TRIGger:EDGE:SLOPe {v}` | POSitive, NEGative, RFALl | Sets or queries the edge type of Edge trigger. (guide p. 394) |
| Trigger · Edge | Level | `:TRIGger:EDGE:LEVel?` | `:TRIGger:EDGE:LEVel {v}` |  | Sets or queries the trigger level of Edge trigger. The unit is the same as that of current amplitude of the selected source. (guide p. 394) |
| Trigger · Pulse | Source | `:TRIGger:PULSe:SOURce?` | `:TRIGger:PULSe:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Pulse trigger. (guide p. 395) |
| Trigger · Pulse | Polarity | `:TRIGger:PULSe:POLarity?` | `:TRIGger:PULSe:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of Pulse trigger. (guide p. 396) |
| Trigger · Pulse | When | `:TRIGger:PULSe:WHEN?` | `:TRIGger:PULSe:WHEN {v}` | GREater, LESS, GLESs | Sets or queries the trigger condition of Pulse trigger. (guide p. 397) |
| Trigger · Pulse | Uwidth | `:TRIGger:PULSe:UWIDth?` | `:TRIGger:PULSe:UWIDth {v}` |  | Sets or queries the pulse upper limit of the Pulse trigger. The default unit is s. (guide p. 398) |
| Trigger · Pulse | Lwidth | `:TRIGger:PULSe:LWIDth?` | `:TRIGger:PULSe:LWIDth {v}` |  | Sets or queries the pulse lower limit of the Pulse trigger. The default unit is s. (guide p. 398) |
| Trigger · Pulse | Level | `:TRIGger:PULSe:LEVel?` | `:TRIGger:PULSe:LEVel {v}` |  | Sets or queries the trigger level of Pulse trigger. The unit is the same as that of the current amplitude. (guide p. 399) |
| Trigger · Slope | Source | `:TRIGger:SLOPe:SOURce?` | `:TRIGger:SLOPe:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Slope trigger. (guide p. 400) |
| Trigger · Slope | Polarity | `:TRIGger:SLOPe:POLarity?` | `:TRIGger:SLOPe:POLarity {v}` | POSitive, NEGative | Sets or queries the edge type of Slope trigger. (guide p. 401) |
| Trigger · Slope | When | `:TRIGger:SLOPe:WHEN?` | `:TRIGger:SLOPe:WHEN {v}` | GREater, LESS, GLESs | Sets or queries the trigger condition of Slope trigger. (guide p. 402) |
| Trigger · Slope | Tupper | `:TRIGger:SLOPe:TUPPer?` | `:TRIGger:SLOPe:TUPPer {v}` |  | Sets or queries the upper time limit value of the Slope trigger. The default unit s. (guide p. 402) |
| Trigger · Slope | Tlower | `:TRIGger:SLOPe:TLOWer?` | `:TRIGger:SLOPe:TLOWer {v}` |  | Sets or queries the lower time limit value of the Slope trigger. The default unit s. (guide p. 403) |
| Trigger · Slope | Window | `:TRIGger:SLOPe:WINDow?` | `:TRIGger:SLOPe:WINDow {v}` | TA, TB, TAB | Sets or queries the vertical window type of Slope trigger. (guide p. 404) |
| Trigger · Slope | Alevel | `:TRIGger:SLOPe:ALEVel?` | `:TRIGger:SLOPe:ALEVel {v}` |  | Sets or queries the upper limit of the trigger level of Slope trigger. The unit is the same as that of the current amplitude. (guide p. 404) |
| Trigger · Slope | Blevel | `:TRIGger:SLOPe:BLEVel?` | `:TRIGger:SLOPe:BLEVel {v}` |  | Sets or queries the lower limit of the trigger level of Slope trigger. The unit is the same as that of the current amplitude. (guide p. 405) |
| Trigger · Video | Source | `:TRIGger:VIDeo:SOURce?` | `:TRIGger:VIDeo:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Video trigger. (guide p. 406) |
| Trigger · Video | Polarity | `:TRIGger:VIDeo:POLarity?` | `:TRIGger:VIDeo:POLarity {v}` | POSitive, NEGative | Sets or queries the video polarity of Video trigger. (guide p. 407) |
| Trigger · Video | Mode | `:TRIGger:VIDeo:MODE?` | `:TRIGger:VIDeo:MODE {v}` | ODDField, EVENfield, LINE, ALINes | Sets or queries the sync type of Video trigger. (guide p. 407) |
| Trigger · Video | Line | `:TRIGger:VIDeo:LINE?` | `:TRIGger:VIDeo:LINE {v}` |  | Sets or queries the line number when the sync type of Video trigger is set to Line. (guide p. 408) |
| Trigger · Video | Level | `:TRIGger:VIDeo:LEVel?` | `:TRIGger:VIDeo:LEVel {v}` |  | Sets or queries the trigger level of Video trigger. The unit is the same as that of the current amplitude. (guide p. 410) |
| Trigger · Pattern | Source | `:TRIGger:PATTern:SOURce?` | `:TRIGger:PATTern:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Pattern trigger. (guide p. 412) |
| Trigger · Duration | Source | `:TRIGger:DURation:SOURce?` | `:TRIGger:DURation:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Duration trigger. (guide p. 415) |
| Trigger · Duration | When | `:TRIGger:DURation:WHEN?` | `:TRIGger:DURation:WHEN {v}` | GREater, LESS, GLESs, UNGLess | Sets or queries the trigger condition of Duration trigger. (guide p. 417) |
| Trigger · Duration | Tupper | `:TRIGger:DURation:TUPPer?` | `:TRIGger:DURation:TUPPer {v}` |  | Sets or queries the upper limit of the duration time of Duration trigger. The default unit is s. (guide p. 418) |
| Trigger · Duration | Tlower | `:TRIGger:DURation:TLOWer?` | `:TRIGger:DURation:TLOWer {v}` |  | Sets or queries the lower limit of the duration time of Duration trigger. The default unit is s. (guide p. 418) |
| Trigger · Timeout | Source | `:TRIGger:TIMeout:SOURce?` | `:TRIGger:TIMeout:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Timeout trigger. (guide p. 421) |
| Trigger · Timeout | Slope | `:TRIGger:TIMeout:SLOPe?` | `:TRIGger:TIMeout:SLOPe {v}` | POSitive, NEGative, RFALl | Sets or queries the edge type of Timeout trigger. (guide p. 421) |
| Trigger · Timeout | Time | `:TRIGger:TIMeout:TIME?` | `:TRIGger:TIMeout:TIME {v}` |  | Sets or queries the timeout value of Timeout trigger. The default unit is s. (guide p. 422) |
| Trigger · Timeout | Level | `:TRIGger:TIMeout:LEVel?` | `:TRIGger:TIMeout:LEVel {v}` |  | Sets or queries the trigger level of Timeout trigger. The unit is the same as that of the current amplitude. (guide p. 423) |
| Trigger · Runt | Source | `:TRIGger:RUNT:SOURce?` | `:TRIGger:RUNT:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Runt trigger. (guide p. 424) |
| Trigger · Runt | Polarity | `:TRIGger:RUNT:POLarity?` | `:TRIGger:RUNT:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of Runt trigger. (guide p. 425) |
| Trigger · Runt | When | `:TRIGger:RUNT:WHEN?` | `:TRIGger:RUNT:WHEN {v}` | NONE, GREater, LESS, GLESs | Sets or queries the trigger conditions of Runt trigger. (guide p. 425) |
| Trigger · Runt | Wupper | `:TRIGger:RUNT:WUPPer?` | `:TRIGger:RUNT:WUPPer {v}` |  | Sets or queries the upper limit of the pulse width of Runt trigger. The default unit is s. (guide p. 426) |
| Trigger · Runt | Wlower | `:TRIGger:RUNT:WLOWer?` | `:TRIGger:RUNT:WLOWer {v}` |  | Sets or queries the lower limit of the pulse width of Runt trigger. The default unit is s. (guide p. 427) |
| Trigger · Runt | Alevel | `:TRIGger:RUNT:ALEVel?` | `:TRIGger:RUNT:ALEVel {v}` |  | Sets or queries the upper limit of the trigger level of Runt trigger. The unit is the same as that of the current amplitude. (guide p. 428) |
| Trigger · Runt | Blevel | `:TRIGger:RUNT:BLEVel?` | `:TRIGger:RUNT:BLEVel {v}` |  | Sets or queries the lower limit of the trigger level of Runt trigger. The unit is the same as that of the current amplitude. (guide p. 428) |
| Trigger · Windows | Source | `:TRIGger:WINDows:SOURce?` | `:TRIGger:WINDows:SOURce {v}` | CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Window trigger. (guide p. 429) |
| Trigger · Windows | Slope | `:TRIGger:WINDows:SLOPe?` | `:TRIGger:WINDows:SLOPe {v}` | POSitive, NEGative, RFALI | Sets or queries the edge type of Windows trigger. (guide p. 430) |
| Trigger · Windows | Position | `:TRIGger:WINDows:POSition?` | `:TRIGger:WINDows:POSition {v}` | EXIT, ENTer, TIME | Sets or queries the trigger position of Window trigger. (guide p. 431) |
| Trigger · Windows | Time | `:TRIGger:WINDows:TIME?` | `:TRIGger:WINDows:TIME {v}` |  | Sets or queries the window time of Window trigger. (guide p. 431) |
| Trigger · Windows | Alevel | `:TRIGger:WINDows:ALEVel?` | `:TRIGger:WINDows:ALEVel {v}` |  | Sets or queries the upper limit of the trigger level of Window trigger. The unit is the same as that of the current amplitude. (guide p. 432 |
| Trigger · Windows | Blevel | `:TRIGger:WINDows:BLEVel?` | `:TRIGger:WINDows:BLEVel {v}` |  | Sets or queries the lower limit of the trigger level of Window trigger. The unit is the same as that of the current amplitude. (guide p. 432 |
| Trigger · Delay | Sa | `:TRIGger:DELay:SA?` | `:TRIGger:DELay:SA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Source A in Delay trigger. (guide p. 433) |
| Trigger · Delay | Aslop | `:TRIGger:DELay:ASLop?` | `:TRIGger:DELay:ASLop {v}` | POSitive, NEGative | Sets or queries the edge type of Edge A in Delay trigger. (guide p. 434) |
| Trigger · Delay | Sb | `:TRIGger:DELay:SB?` | `:TRIGger:DELay:SB {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Source B in Delay trigger. (guide p. 435) |
| Trigger · Delay | Bslop | `:TRIGger:DELay:BSLop?` | `:TRIGger:DELay:BSLop {v}` | POSitive, NEGative | Sets or queries the edge type of Edge B in Delay trigger. (guide p. 436) |
| Trigger · Delay | Type | `:TRIGger:DELay:TYPE?` | `:TRIGger:DELay:TYPE {v}` | GREater, LESS, GLESs, GOUT | Sets or queries the trigger condition of the Delay trigger. (guide p. 436) |
| Trigger · Delay | Tupper | `:TRIGger:DELay:TUPPer?` | `:TRIGger:DELay:TUPPer {v}` |  | Sets or queries the upper limit of delay time of the Delay trigger. The default unit is s. (guide p. 437) |
| Trigger · Delay | Tlower | `:TRIGger:DELay:TLOWer?` | `:TRIGger:DELay:TLOWer {v}` |  | Sets or queries the lower limit of delay time of the Delay trigger. The default unit is s. (guide p. 438) |
| Trigger · Delay | Alevel | `:TRIGger:DELay:ALEVel?` | `:TRIGger:DELay:ALEVel {v}` |  | Sets or queries the threshold level of Source A of Delay trigger. The unit is the same as that of the current amplitude. (guide p. 439) |
| Trigger · Delay | Blevel | `:TRIGger:DELay:BLEVel?` | `:TRIGger:DELay:BLEVel {v}` |  | Sets or queries the threshold level of Source B of Delay trigger. The unit is the same as that of the current amplitude. (guide p. 439) |
| Trigger · Shold | Dsrc | `:TRIGger:SHOLd:DSRC?` | `:TRIGger:SHOLd:DSRC {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of Setup&Hold trigger. (guide p. 440) |
| Trigger · Shold | Csrc | `:TRIGger:SHOLd:CSRC?` | `:TRIGger:SHOLd:CSRC {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of Setup&Hold trigger. (guide p. 441) |
| Trigger · Shold | Slope | `:TRIGger:SHOLd:SLOPe?` | `:TRIGger:SHOLd:SLOPe {v}` | POSitive, NEGative | Sets or queries the edge type of Setup&Hold trigger. (guide p. 442) |
| Trigger · Shold | Pattern | `:TRIGger:SHOLd:PATTern?` | `:TRIGger:SHOLd:PATTern {v}` | H, L | Sets or queries the data type of Setup&Hold trigger. (guide p. 443) |
| Trigger · Shold | Type | `:TRIGger:SHOLd:TYPE?` | `:TRIGger:SHOLd:TYPE {v}` | SETup, HOLD, SETHold | Sets or queries the trigger condition of Setup/Hold trigger. (guide p. 443) |
| Trigger · Shold | Stime | `:TRIGger:SHOLd:STIMe?` | `:TRIGger:SHOLd:STIMe {v}` |  | Sets or queries the setup time of Setup&Hold trigger. The default unit is s. (guide p. 444) |
| Trigger · Shold | Htime | `:TRIGger:SHOLd:HTIMe?` | `:TRIGger:SHOLd:HTIMe {v}` |  | Sets or queries the hold time of Setup&Hold trigger. The default unit is s. (guide p. 445) |
| Trigger · Shold | Dlevel | `:TRIGger:SHOLd:DLEVel?` | `:TRIGger:SHOLd:DLEVel {v}` |  | Sets or queries the trigger level of the data source. The unit is the same as that of the current amplitude. (guide p. 446) |
| Trigger · Shold | Clevel | `:TRIGger:SHOLd:CLEVel?` | `:TRIGger:SHOLd:CLEVel {v}` |  | Sets or queries the trigger level of the clock source. The unit is the same as that of the current amplitude. (guide p. 446) |
| Trigger · Nedge | Source | `:TRIGger:NEDGe:SOURce?` | `:TRIGger:NEDGe:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of Edge trigger. (guide p. 448) |
| Trigger · Nedge | Slope | `:TRIGger:NEDGe:SLOPe?` | `:TRIGger:NEDGe:SLOPe {v}` | POSitive, NEGative | Sets or queries the edge type of the Nth Edge trigger. (guide p. 448) |
| Trigger · Nedge | Idle | `:TRIGger:NEDGe:IDLE?` | `:TRIGger:NEDGe:IDLE {v}` |  | Sets or queries the idle time of the Nth Edge trigger. The default unit is s. (guide p. 449) |
| Trigger · Nedge | Edge | `:TRIGger:NEDGe:EDGE?` | `:TRIGger:NEDGe:EDGE {v}` |  | Sets or queries the number of edges of the Nth Edge trigger. (guide p. 450) |
| Trigger · RS232 | Source | `:TRIGger:RS232:SOURce?` | `:TRIGger:RS232:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of RS232 trigger. (guide p. 451) |
| Trigger · RS232 | Level | `:TRIGger:RS232:LEVel?` | `:TRIGger:RS232:LEVel {v}` |  | Sets or queries the trigger level of RS232 trigger. The unit is the same as that of the current amplitude. (guide p. 452) |
| Trigger · RS232 | Polarity | `:TRIGger:RS232:POLarity?` | `:TRIGger:RS232:POLarity {v}` | POSitive, NEGative | Sets or queries the pulse polarity of RS232 trigger. (guide p. 453) |
| Trigger · RS232 | When | `:TRIGger:RS232:WHEN?` | `:TRIGger:RS232:WHEN {v}` | STARt, ERRor, CERRor, DATA | Sets or queries the trigger condition of RS232 trigger. (guide p. 454) |
| Trigger · RS232 | Data | `:TRIGger:RS232:DATA?` | `:TRIGger:RS232:DATA {v}` |  | Sets or queries the data value of RS232 trigger when the trigger condition is "Data". (guide p. 454) |
| Trigger · RS232 | Baud | `:TRIGger:RS232:BAUD?` | `:TRIGger:RS232:BAUD {v}` |  | Sets or queries the baud rate of RS232 trigger. The default unit is bps. (guide p. 455) |
| Trigger · RS232 | Width | `:TRIGger:RS232:WIDTh?` | `:TRIGger:RS232:WIDTh {v}` | 5, 6, 7, 8 | Sets or queries the data width of RS232 trigger when the trigger condition is "Data". (guide p. 455) |
| Trigger · RS232 | Stop | `:TRIGger:RS232:STOP?` | `:TRIGger:RS232:STOP {v}` | 1, 1.5, 2 | Sets or queries the stop bits of RS232 trigger. (guide p. 456) |
| Trigger · RS232 | Parity | `:TRIGger:RS232:PARity?` | `:TRIGger:RS232:PARity {v}` | EVEN, ODD, NONE | Sets or queries the check mode of RS232 trigger. (guide p. 457) |
| Trigger · IIC | Scl | `:TRIGger:IIC:SCL?` | `:TRIGger:IIC:SCL {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source channel of the clock line of I2C trigger. (guide p. 458) |
| Trigger · IIC | Clevel | `:TRIGger:IIC:CLEVel?` | `:TRIGger:IIC:CLEVel {v}` |  | Sets or queries the trigger level of the clock line in I2C trigger. The unit is the same as that of the current amplitude. (guide p. 459) |
| Trigger · IIC | Sda | `:TRIGger:IIC:SDA?` | `:TRIGger:IIC:SDA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source channel of the data line of I2C trigger. (guide p. 459) |
| Trigger · IIC | Dlevel | `:TRIGger:IIC:DLEVel?` | `:TRIGger:IIC:DLEVel {v}` |  | Sets or queries the trigger level of the data line in I2C trigger. The unit is the same as that of the current amplitude. (guide p. 460) |
| Trigger · IIC | When | `:TRIGger:IIC:WHEN?` | `:TRIGger:IIC:WHEN {v}` | STARt, RESTart, STOP, NACKnowledge, ADDRess, DATA, ADATa | Sets or queries the trigger condition of I2C trigger. (guide p. 461) |
| Trigger · IIC | Awidth | `:TRIGger:IIC:AWIDth?` | `:TRIGger:IIC:AWIDth {v}` | 7, 8, 10 | Sets or queries the address width of I2C trigger when the trigger condition is "ADDRess" or "ADATa". (guide p. 462) |
| Trigger · IIC | Address | `:TRIGger:IIC:ADDRess?` | `:TRIGger:IIC:ADDRess {v}` |  | Sets or queries the address of I2C trigger when the trigger condition is "ADDRess" or "ADATa". (guide p. 463) |
| Trigger · IIC | Direction | `:TRIGger:IIC:DIRection?` | `:TRIGger:IIC:DIRection {v}` | READ, WRITe, RWRite | Sets or queries the data direction of I2C trigger when the trigger condition is "ADDRess" or "ADATa". (guide p. 463) |
| Trigger · IIC | Dbytes | `:TRIGger:IIC:DBYTes?` | `:TRIGger:IIC:DBYTes {v}` |  | Sets or queries of the data bytes of I2C trigger when the trigger condition is "DATA" or "ADATa". (guide p. 464) |
| Trigger · IIC | Data | `:TRIGger:IIC:DATA?` | `:TRIGger:IIC:DATA {v}` |  | Sets or queries the data value of I2C trigger when the trigger condition is "DATA" or "ADATa". (guide p. 465) |
| Trigger · IIC | Currbit | `:TRIGger:IIC:CURRbit?` | `:TRIGger:IIC:CURRbit {v}` |  | Sets or queries the current bit of the I2C trigger data. (guide p. 465) |
| Trigger · IIC | Code | `:TRIGger:IIC:CODE?` | `:TRIGger:IIC:CODE {v}` | 0, 1, 255 | Sets or queries the data value of a certain bit of I2C trigger. (guide p. 466) |
| Trigger · SPI | Clk | `:TRIGger:SPI:CLK?` | `:TRIGger:SPI:CLK {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the clock line of SPI trigger. (guide p. 467) |
| Trigger · SPI | Scl | `:TRIGger:SPI:SCL?` | `:TRIGger:SPI:SCL {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the clock line of SPI trigger. (guide p. 468) |
| Trigger · SPI | Clevel | `:TRIGger:SPI:CLEVel?` | `:TRIGger:SPI:CLEVel {v}` |  | Sets or queries the trigger level of the clock channel of SPI trigger. The unit is the same as that of the current amplitude. (guide p. 469) |
| Trigger · SPI | Slope | `:TRIGger:SPI:SLOPe?` | `:TRIGger:SPI:SLOPe {v}` | POSitive, NEGative | Sets or queries the type of the clock edge of SPI trigger. (guide p. 469) |
| Trigger · SPI | Miso | `:TRIGger:SPI:MISO?` | `:TRIGger:SPI:MISO {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the data line of SPI trigger. (guide p. 470) |
| Trigger · SPI | Sda | `:TRIGger:SPI:SDA?` | `:TRIGger:SPI:SDA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the channel source of the data line of SPI trigger. (guide p. 471) |
| Trigger · SPI | Dlevel | `:TRIGger:SPI:DLEVel?` | `:TRIGger:SPI:DLEVel {v}` |  | Sets or queries the trigger level of the data channel of SPI trigger. The unit is the same as that of the current amplitude. (guide p. 472) |
| Trigger · SPI | When | `:TRIGger:SPI:WHEN?` | `:TRIGger:SPI:WHEN {v}` | CS, TIMeout | Sets or queries the trigger condition of SPI trigger. (guide p. 472) |
| Trigger · SPI | Cs | `:TRIGger:SPI:CS?` | `:TRIGger:SPI:CS {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the source channel of the CS line when the trigger condition of SPI is set to CS. (guide p. 473) |
| Trigger · SPI | Slevel | `:TRIGger:SPI:SLEVel?` | `:TRIGger:SPI:SLEVel {v}` |  | Sets or queries the trigger level of the CS channel of SPI trigger. The unit is the same as that of the current amplitude. (guide p. 474) |
| Trigger · SPI | Mode | `:TRIGger:SPI:MODE?` | `:TRIGger:SPI:MODE {v}` | HIGH, LOW | Sets or queries the CS mode of SPI trigger when the trigger condition is "CS". (guide p. 475) |
| Trigger · SPI | Timeout | `:TRIGger:SPI:TIMeout?` | `:TRIGger:SPI:TIMeout {v}` |  | Sets or queries the timeout value when the trigger condition of SPI trigger is "Timeout". The default unit is s. (guide p. 475) |
| Trigger · SPI | Width | `:TRIGger:SPI:WIDTh?` | `:TRIGger:SPI:WIDTh {v}` |  | Sets or queries the data width of data channel in SPI trigger. (guide p. 476) |
| Trigger · SPI | Data | `:TRIGger:SPI:DATA?` | `:TRIGger:SPI:DATA {v}` |  | Sets or queries the data value of SPI trigger. (guide p. 477) |
| Trigger · SPI | Currbit | `:TRIGger:SPI:CURRbit?` | `:TRIGger:SPI:CURRbit {v}` |  | Sets or queries the current bit of the SPI trigger data. (guide p. 477) |
| Trigger · SPI | Code | `:TRIGger:SPI:CODE?` | `:TRIGger:SPI:CODE {v}` | 0, 1, 255 | Sets or queries the data value of a certain bit of SPI trigger. (guide p. 478) |
| Trigger · CAN | Baud | `:TRIGger:CAN:BAUD?` | `:TRIGger:CAN:BAUD {v}` |  | Sets or queries the signal rate of CAN trigger. The unit is bps. (guide p. 479) |
| Trigger · CAN | Source | `:TRIGger:CAN:SOURce?` | `:TRIGger:CAN:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of CAN trigger. (guide p. 479) |
| Trigger · CAN | Stype | `:TRIGger:CAN:STYPe?` | `:TRIGger:CAN:STYPe {v}` | H, L, RXTX, DIFFerential | Sets or queries the signal type of CAN trigger. (guide p. 480) |
| Trigger · CAN | When | `:TRIGger:CAN:WHEN?` | `:TRIGger:CAN:WHEN {v}` | SOF, EOF, IDRemote, OVERload, IDFRame, DATaframe, IDData, ERFRame, ERANswer, ERCHeck, ERFormat, ERRandom, ERBit | Sets or queries the trigger condition of CAN trigger. (guide p. 481) |
| Trigger · CAN | Spoint | `:TRIGger:CAN:SPOint?` | `:TRIGger:CAN:SPOint {v}` |  | Sets or queries the sample point position of CAN trigger (expressed in %). (guide p. 483) |
| Trigger · CAN | Extended | `:TRIGger:CAN:EXTended?` | `:TRIGger:CAN:EXTended {v}` |  | Enables or disables the extended ID when the trigger condition of CAN trigger is "Remote ID" or "Frame ID"; queries whether the extended ID  |
| Trigger · CAN | Define | `:TRIGger:CAN:DEFine?` | `:TRIGger:CAN:DEFine {v}` | DATA, ID | Sets Define to ID or Data when the trigger condition of CAN trigger is set to Data or ID; queries Define to ID or Data when the trigger cond |
| Trigger · CAN | Dwidth | `:TRIGger:CAN:DWIDth?` | `:TRIGger:CAN:DWIDth {v}` |  | Sets or queries the data width of CAN trigger when the trigger condition is "DATaframe" or "IDData". (guide p. 485) |
| Trigger · CAN | Data | `:TRIGger:CAN:DATA?` | `:TRIGger:CAN:DATA {v}` |  | Sets or queries the data value of CAN trigger. (guide p. 485) |
| Trigger · CAN | Currbit | `:TRIGger:CAN:CURRbit?` | `:TRIGger:CAN:CURRbit {v}` |  | Sets or queries the current bit of the CAN trigger data. (guide p. 486) |
| Trigger · CAN | Code | `:TRIGger:CAN:CODE?` | `:TRIGger:CAN:CODE {v}` | 0, 1, 255 | Sets or queries the data value of a certain bit of CAN trigger. (guide p. 487) |
| Trigger · CAN | Level | `:TRIGger:CAN:LEVel?` | `:TRIGger:CAN:LEVel {v}` |  | Sets or queries the trigger level of CAN trigger. Its unit is the same as that of the current amplitude. (guide p. 488) |
| Trigger · CAN | Fdbaud | `:TRIGger:CAN:FDBaud?` | `:TRIGger:CAN:FDBaud {v}` |  | Sets or queries the CAN-FD baud rate of CAN trigger. The unit is bps. (guide p. 488) |
| Trigger · CAN | Fdspoint | `:TRIGger:CAN:FDSPoint?` | `:TRIGger:CAN:FDSPoint {v}` |  | Sets or queries the FD sample position of CAN trigger (expressed in percentage). (guide p. 489) |
| Trigger · LIN | Source | `:TRIGger:LIN:SOURce?` | `:TRIGger:LIN:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of LIN trigger. (guide p. 490) |
| Trigger · LIN | Level | `:TRIGger:LIN:LEVel?` | `:TRIGger:LIN:LEVel {v}` |  | Sets or queries the trigger level of LIN trigger. Its unit is the same as that of the current amplitude. (guide p. 491) |
| Trigger · LIN | Standard | `:TRIGger:LIN:STANdard?` | `:TRIGger:LIN:STANdard {v}` | 1X, 2X, BOTH | Sets or queries the protocol version of LIN trigger. (guide p. 491) |
| Trigger · LIN | Baud | `:TRIGger:LIN:BAUD?` | `:TRIGger:LIN:BAUD {v}` |  | Sets or queries the baud rate of LIN trigger. The default unit is bps. (guide p. 492) |
| Trigger · LIN | Samplepoint | `:TRIGger:LIN:SAMPlepoint?` | `:TRIGger:LIN:SAMPlepoint {v}` |  | Sets or queries the sample position of LIN trigger. (guide p. 492) |
| Trigger · LIN | When | `:TRIGger:LIN:WHEN?` | `:TRIGger:LIN:WHEN {v}` | SYNCbreak, ID, DATA, IDData, SLEep, WAKeup, ERRor | Sets or queries the trigger condition of LIN trigger. (guide p. 493) |
| Trigger · LIN | Error | `:TRIGger:LIN:ERRor?` | `:TRIGger:LIN:ERRor {v}` | SYNC, ID, CHECk | Sets or queries the error type of LIN trigger when the trigger condition is "Data". (guide p. 494) |
| Trigger · LIN | ID | `:TRIGger:LIN:ID?` | `:TRIGger:LIN:ID {v}` |  | Sets or queries the ID value of LIN trigger when the trigger condition is "Data & ID". (guide p. 494) |
| Trigger · LIN | Data | `:TRIGger:LIN:DATA?` | `:TRIGger:LIN:DATA {v}` |  | Sets or queries the data value of LIN trigger when the trigger condition is "Data". (guide p. 495) |
| Trigger · LIN | Currbit | `:TRIGger:LIN:CURRbit?` | `:TRIGger:LIN:CURRbit {v}` |  | Sets or queries the current bit of the LIN trigger data. (guide p. 496) |
| Trigger · LIN | Code | `:TRIGger:LIN:CODE?` | `:TRIGger:LIN:CODE {v}` | 0, 1, 255 | Sets or queries the data value of a certain bit of LIN trigger. (guide p. 496) |
| Trigger · IIS · Source | Clock | `:TRIGger:IIS:SOURce:CLOCk?` | `:TRIGger:IIS:SOURce:CLOCk {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the clock source of the I2S trigger. (guide p. 497) |
| Trigger · IIS | Clevel | `:TRIGger:IIS:CLEVel?` | `:TRIGger:IIS:CLEVel {v}` |  | Sets or queries the trigger level of the clock line source in I2S trigger. The unit is V. (guide p. 498) |
| Trigger · IIS · Source | Wselect | `:TRIGger:IIS:SOURce:WSELect?` | `:TRIGger:IIS:SOURce:WSELect {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the audio channel of the I2S trigger. (guide p. 499) |
| Trigger · IIS | Slevel | `:TRIGger:IIS:SLEVel?` | `:TRIGger:IIS:SLEVel {v}` |  | Sets or queries the trigger level of the frame clock line source in I2S trigger. The unit is V. (guide p. 500) |
| Trigger · IIS · Source | Data | `:TRIGger:IIS:SOURce:DATA?` | `:TRIGger:IIS:SOURce:DATA {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the data source of the I2S trigger. (guide p. 500) |
| Trigger · IIS | Dlevel | `:TRIGger:IIS:DLEVel?` | `:TRIGger:IIS:DLEVel {v}` |  | Sets or queries the trigger level of the data line source in I2S trigger. The unit is V. (guide p. 501) |
| Trigger · IIS · Clock | Slope | `:TRIGger:IIS:CLOCk:SLOPe?` | `:TRIGger:IIS:CLOCk:SLOPe {v}` | NEGative, POSitive | Sets or queries the type of the clock edge of I2S trigger. (guide p. 502) |
| Trigger · IIS | Audio | `:TRIGger:IIS:AUDio?` | `:TRIGger:IIS:AUDio {v}` | RIGHt, LEFT, EITHer | Sets or queries the audio state of I2S trigger. (guide p. 503) |
| Trigger · IIS | When | `:TRIGger:IIS:WHEN?` | `:TRIGger:IIS:WHEN {v}` | EQUal, NOTequal, LESSthan, GREaterthan, INRange, OUTRange | Sets or queries the trigger condition of I2S trigger. (guide p. 503) |
| Trigger · IIS | Uwidth | `:TRIGger:IIS:UWIDth?` | `:TRIGger:IIS:UWIDth {v}` |  | Sets or queries the user width of I2S trigger. (guide p. 504) |
| Trigger · IIS | Width | `:TRIGger:IIS:WIDTh?` | `:TRIGger:IIS:WIDTh {v}` |  | Sets or queries the width of I2S trigger. (guide p. 505) |
| Trigger · IIS | Alignment | `:TRIGger:IIS:ALIGnment?` | `:TRIGger:IIS:ALIGnment {v}` | LJ, RJ, IIS | Sets or queries the alignment mode of the I2S trigger. (guide p. 505) |
| Trigger · IIS | Data | `:TRIGger:IIS:DATA?` | `:TRIGger:IIS:DATA {v}` |  | Sets or queries the data value of I2S trigger when the trigger condition is "=" or "≠". (guide p. 506) |
| Trigger · IIS | Dmin | `:TRIGger:IIS:DMIN?` | `:TRIGger:IIS:DMIN {v}` |  | Sets or queries the specified bit for the data min. of I2S trigger. (guide p. 507) |
| Trigger · IIS | Dmax | `:TRIGger:IIS:DMAX?` | `:TRIGger:IIS:DMAX {v}` |  | Sets or queries the data max. value of the I2S trigger. (guide p. 507) |
| Trigger · IIS | Code | `:TRIGger:IIS:CODE?` | `:TRIGger:IIS:CODE {v}` | 0, 1, 255 | Sets or queries the data value of a certain bit of I2S trigger. (guide p. 508) |
| Trigger · Flexray | Source | `:TRIGger:FLEXray:SOURce?` | `:TRIGger:FLEXray:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of FlexRay trigger. (guide p. 509) |
| Trigger · Flexray | Level | `:TRIGger:FLEXray:LEVel?` | `:TRIGger:FLEXray:LEVel {v}` |  | Sets or queries the trigger level of FlexRay trigger. Its unit is the same as that of the current amplitude. (guide p. 510) |
| Trigger · Flexray | Baud | `:TRIGger:FLEXray:BAUD?` | `:TRIGger:FLEXray:BAUD {v}` | 2500000, 5000000, 10000000 | Sets or queries the signal rate of FlexRay trigger. The default unit is bps. (guide p. 511) |
| Trigger · Flexray | Ch | `:TRIGger:FLEXray:CH?` | `:TRIGger:FLEXray:CH {v}` | A, B | Sets or queries the channel of FlexRay trigger. (guide p. 511) |
| Trigger · Flexray | When | `:TRIGger:FLEXray:WHEN?` | `:TRIGger:FLEXray:WHEN {v}` | FRAMe, ERRor, TSS | Sets or queries the trigger condition of FLEXray trigger. (guide p. 512) |
| Trigger · Flexray | Pos | `:TRIGger:FLEXray:POS?` | `:TRIGger:FLEXray:POS {v}` | TSS, FSS, FES, DTS | Sets or queries the position of FlexRay trigger when the trigger condition is Position. (guide p. 512) |
| Trigger · Flexray | Frame | `:TRIGger:FLEXray:FRAMe?` | `:TRIGger:FLEXray:FRAMe {v}` | NULL, SYNC, STAR, ANY | Sets or queries the frame type of FlexRay trigger. (guide p. 513) |
| Trigger · Flexray | Error | `:TRIGger:FLEXray:ERRor?` | `:TRIGger:FLEXray:ERRor {v}` | HEAD, TRAiler, DECode, ANY | Sets or queries the error type of FlexRay trigger when the trigger condition is Error. (guide p. 514) |
| Trigger · Flexray | Define | `:TRIGger:FLEXray:DEFine?` | `:TRIGger:FLEXray:DEFine {v}` | CYCLe, ID | Sets or queries to use ID or Cyc Count to define the trigger condition of FlexRay trigger when the trigger condition is set to Frame. (guide |
| Trigger · Flexray | Cyccomp | `:TRIGger:FLEXray:CYCComp?` | `:TRIGger:FLEXray:CYCComp {v}` | EQU, NOT, GRE, LESS, INR, OUTR | Sets or queries the CYC comparison condition of FlexRay trigger when the trigger condition is set to Frame. (guide p. 515) |
| Trigger · Flexray | Maxcy | `:TRIGger:FLEXray:MAXCy?` | `:TRIGger:FLEXray:MAXCy {v}` |  | Sets or queries the upper limit of cycle count of FlexRay trigger. (guide p. 516) |
| Trigger · Flexray | Mincy | `:TRIGger:FLEXray:MINCy?` | `:TRIGger:FLEXray:MINCy {v}` |  | Sets or queries the lower limit of cycle count of FlexRay trigger. (guide p. 516) |
| Trigger · Flexray | Idcmp | `:TRIGger:FLEXray:IDCMp?` | `:TRIGger:FLEXray:IDCMp {v}` | EQUal, NOTequal, GREaterthan, LESSthan, INRange, OUTRange | Sets or queries the ID comparison of FlexRay trigger when the trigger condition is set to Frame or Symbol. (guide p. 517) |
| Trigger · Flexray | Minid | `:TRIGger:FLEXray:MINid?` | `:TRIGger:FLEXray:MINid {v}` |  | Sets or queries the ID Min value of FlexRay trigger when the trigger condition is set to Frame or Symbol. (guide p. 518) |
| Trigger · Flexray | Maxid | `:TRIGger:FLEXray:MAXid?` | `:TRIGger:FLEXray:MAXid {v}` |  | Sets or queries the ID upper limit of FlexRay trigger. (guide p. 518) |
| Trigger · M1553 | Source | `:TRIGger:M1553:SOURce?` | `:TRIGger:M1553:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4 | Sets or queries the trigger source of M1553 trigger. (guide p. 520) |
| Trigger · M1553 | Alevel | `:TRIGger:M1553:ALEVel?` | `:TRIGger:M1553:ALEVel {v}` |  | Sets or queries Level A of M1553 trigger. The unit is the same as that of the current amplitude. (guide p. 520) |
| Trigger · M1553 | Blevel | `:TRIGger:M1553:BLEVel?` | `:TRIGger:M1553:BLEVel {v}` |  | Sets or queries Level B of 1553B trigger. The unit is the same as that of the current amplitude. (guide p. 521) |
| Trigger · M1553 | Polarity | `:TRIGger:M1553:POLarity?` | `:TRIGger:M1553:POLarity {v}` | POSitive, NEGative | Sets or queries the polarity of M1553 trigger. (guide p. 522) |
| Trigger · M1553 | When | `:TRIGger:M1553:WHEN?` | `:TRIGger:M1553:WHEN {v}` | SYNCbreak, DATA, CMD, STATus, ERRor | Sets or queries the trigger condition of M1553 trigger. (guide p. 522) |
| Trigger · M1553 | Sync | `:TRIGger:M1553:SYNC?` | `:TRIGger:M1553:SYNC {v}` | DATA, STATus, ALL | Sets or queries the sync type of M1553 trigger when the trigger condition is Sync. (guide p. 523) |
| Trigger · M1553 | Error | `:TRIGger:M1553:ERRor?` | `:TRIGger:M1553:ERRor {v}` | SYNC, ERR | Sets or queries the M1553 trigger error type. (guide p. 524) |
| Trigger · M1553 | Datcomp | `:TRIGger:M1553:DATComp?` | `:TRIGger:M1553:DATComp {v}` | EQUal, NOTequal, GREaterthan, LESSthan, INRange, OUTRange | Sets or queries the comparison type of M1553 trigger when the trigger condition is "DATA". (guide p. 524) |
| Trigger · M1553 | Datvalue | `:TRIGger:M1553:DATValue?` | `:TRIGger:M1553:DATValue {v}` |  | Sets or queries the data value of 1553 trigger. (guide p. 525) |
| Trigger · M1553 | Dmax | `:TRIGger:M1553:DMAX?` | `:TRIGger:M1553:DMAX {v}` |  | Sets or queries the bit of data max. of M1553 trigger. (guide p. 526) |
| Trigger · M1553 | Dmin | `:TRIGger:M1553:DMIN?` | `:TRIGger:M1553:DMIN {v}` |  | Sets or queries the bit of data min. of M1553 trigger. (guide p. 526) |
| Trigger · M1553 | Drta | `:TRIGger:M1553:DRTA?` | `:TRIGger:M1553:DRTA {v}` |  | Sets or queries the data value of M1553 trigger. (guide p. 527) |
| Trigger · M1553 | Dbit | `:TRIGger:M1553:DBIT?` | `:TRIGger:M1553:DBIT {v}` |  | Sets or queries the bit of bit time of M1553 trigger when the trigger condition is set to "RAT+11Bit". (guide p. 528) |
| Trigger · M1553 | Code | `:TRIGger:M1553:CODE?` | `:TRIGger:M1553:CODE {v}` | 0, 1, 255 | Sets or queries the data value of a certain bit of M1553 trigger. (guide p. 528) |
| Waveform | Source | `:WAVeform:SOURce?` | `:WAVeform:SOURce {v}` | D0, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, CHANnel1, CHANnel2, CHANnel3, CHANnel4, MATH1, … | Sets or queries the source channel of waveform data reading. (guide p. 532) |
| Waveform | Mode | `:WAVeform:MODE?` | `:WAVeform:MODE {v}` | NORMal, MAXimum, RAW | Sets or queries the mode of the :WAVeform:DATA? command in reading data. (guide p. 533) |
| Waveform | Points | `:WAVeform:POINts?` | `:WAVeform:POINts {v}` |  | Sets or queries the number of the waveform points to be read in the current mode. (guide p. 534) |
| Waveform | Start | `:WAVeform:STARt?` | `:WAVeform:STARt {v}` |  | Sets or queries the start position of waveform data reading. (guide p. 540) |
| Waveform | Stop | `:WAVeform:STOP?` | `:WAVeform:STOP {v}` |  | Sets or queries the stop position of waveform data reading. (guide p. 540) |
| Actions | Clear |  | `:CLEar` |  | Clears all the waveforms on the screen. This command functions the same as the front-panel key . |
| Actions | Run |  | `:RUN` |  | The :RUN command starts running the oscilloscope This command functions the same as clicking or tapping the icon in the quick operation bar  |
| Actions | Stop |  | `:STOP` |  | The :STOP command stops running the oscilloscope. This command functions the same as clicking or tapping the icon in the quick operation bar |
| Actions | Single |  | `:SINGle` |  | Performs a single trigger. Sets the trigger mode of the oscilloscope to "Single". This command functions the same as sending the :TRIGger:SW |
| Actions | Tforce |  | `:TFORce` |  | Generates a trigger signal forcefully. This command is only applicable to the normal and single trigger modes. Refer to the :TRIGger:SWEep c |
| Actions | Autoset |  | `:AUToset` |  | Enables the waveform auto setting function. The oscilloscope will automatically adjust the vertical scale, horizontal time base, and trigger |
| Actions | Clear |  | `:DISPlay:CLEar` |  | Clears all the waveforms on the screen. |
| Actions | Clear |  | `:MEASure:CLEar` |  | Clears all the enabled measurement items. |
| Actions | Reset |  | `:MEASure:STATistic:RESet` |  | Clears the history statistics data and makes statistics again. |
