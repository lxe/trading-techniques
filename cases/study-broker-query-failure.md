# An open-order timeout during liquidation

**regression**

The earlier synchronization routine returned silently on query errors. The revision records failure, blocks direct submissions and stops the liquidation handler. A simulated timeout fixture requires zero submissions during liquidation, subset reconciliation, a risk sweep and a direct call. On recovery it supplies an existing sell order for 700 and expects adoption without another submission. The fixture covers a raised exception. The revised reader still interprets a false-valued response as empty, so the same protection is unproven for an ambiguous null or a partial page.
