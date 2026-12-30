# Separate matching behavior for direct and fund positions

**regression**

The inspected simulation excludes selected direct crypto holdings while permitting the corresponding fund shares to enter its equity matching routine. A direct-position fixture expects no deferral after a five-day repurchase, while a fund fixture expects a $500 deferral. The implementation searches by instrument. These examples describe a configured policy and do not determine legal equivalence across instruments or accounts.
