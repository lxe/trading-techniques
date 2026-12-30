# Opening a 559 MB store without archive decoding

**measured**

A 19-year market store with 13.07 million minute bars used a 64-byte-aligned binary companion. The reported opening time was 0.67 ms, compared with 1,748 ms through the archive reader. This measures opening an existing store and excludes construction and subsequent page access. The loader checks source size and modification time and verifies the companion length. These checks cannot detect every same-size replacement. The regression fixture compares a round trip and replaces the source to exercise regeneration.
