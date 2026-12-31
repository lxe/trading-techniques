# A single helper edit in a multi-module strategy

**regression**

The compiler retained a whole-strategy digest and added a second lookup keyed by source bytes, module stem, transformation version, Python version, extension suffix, code generator and compiler identifier. A patch experiment reported partial recompilation with unchanged audit results. A separate regression changes a helper’s target to 0.25 and compares the updated compiled value path with interpretation. It does not count individual compiler invocations. The inspected module key omits explicit optimization flags and host CPU features despite native targeting, so sharing binaries across unlike build hosts requires stronger keys.

A subsequent fix replaced hard links with copies and detected old cache entries that shared an inode across directories. The new regression loads three variants in a single process, changes only the helper’s return value to 111, 222 and 333, and requires each compiled variant to report its own value.
