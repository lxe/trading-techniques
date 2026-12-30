# Frozen multi-file compilation

**implemented**

The launcher checked required modules, created an isolated cloud project, hashed each source and stored the upload manifest with the compilation reference. It used the same build for several parameter sets. A separate launcher checked the existing file list before upload and treated a missing compiler verdict after 40 polls as a timeout. The hashes in the first launcher cover submitted source, which leaves remote content verification as an additional safeguard.
