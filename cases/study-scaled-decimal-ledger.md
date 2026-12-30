# Accelerating decimal accounting with scaled integers

**implemented**

The native Zig decimal implementation uses signed 128-bit mantissas, cached powers of ten, checked short operations and 256-bit intermediates. Its account stores separate quantities, cash, fees and dividends. The Python unit suite checks exact holding valuation at fractional prices. The numerical example is an illustrative accounting fixture.
