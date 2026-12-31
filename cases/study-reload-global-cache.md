# Re-registering a module dictionary between compiled runs

**regression**

The compiler initially used shared module tracking across global lookups. A review identified stale values as a risk when a replacement dictionary was registered without advancing the shared generation. The revised native hook advances it upon successful registration and on watched writes. The compiler also uses an all-ones initial generation sentinel. A regression compares logs from two compiled runs in the same process against interpretation. It reuses the same source, so it does not directly test two different threshold values or a mutation to built-ins.
