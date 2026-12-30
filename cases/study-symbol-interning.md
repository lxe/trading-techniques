# Reusing instrument objects in high-frequency lookups

**implemented**

The QCSymbol implementation in the local simulator interns by uppercased ticker, market and security type, while object equality compares ticker and security type. Its cross-market behavior therefore requires care before reuse outside the original universe. The source’s separate ticker-resolution cache also remembers missing lookups.
