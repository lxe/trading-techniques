# Batching independent fill calculations across a native boundary

**implemented**

The Zig bridge exposes both a scalar decimal path and batch_fill_and_fee_f64. Its batch wrapper converts arrays to contiguous uint8, int64 and float64 buffers. The examples include a native-versus-Python order benchmark. Length validation is a recommended guard when adapting this interface.
