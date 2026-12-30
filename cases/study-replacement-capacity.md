# One purchase shared by two matching windows

**regression**

The fixture places one 100-unit purchase between two loss sales. It expects $2,000 deferred, a $1,000 recognized short-term loss and zero unapplied forward adjustments. The implementation computes opening quantities in an initial position pass, decrements future availability when reserving units and marks the resulting adjusted lots as used. Its future-fill index is suitable for retrospective reporting and would disclose future events if reused by a decision callback.
