# A proxy allocation across a policy cutoff

**regression**

A fixture warmed the allocation cache on December 31 with the preferred product unavailable. On January 1 the component weights were unchanged, but the temporary proxy had to receive zero weight. A separate direct request for 100 units of the restricted product had to return no ticket and leave holdings at zero. The suite reported a pass after adding the eligibility flag to the key and checking purchases at submission. The first call warmed the cache without asserting a positive initial proxy weight, so the stronger two-sided test adds that control.
