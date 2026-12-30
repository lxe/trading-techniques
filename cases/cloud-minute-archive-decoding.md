# Minute archive conversion into local columns

**implemented**

The converter interpreted equity minute timestamps as New York milliseconds from midnight, advanced one minute and divided encoded prices by 10,000. Quote closes came from zero-based columns four and nine. The conversion joined trade and quote rows by completion time, carried fields forward and inserted zero volume for missing trades. Preserving original observation flags would make those substitutions auditable.
