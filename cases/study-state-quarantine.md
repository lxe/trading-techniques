# Three persistence faults that must block a resale

**regression**

A regression suite reported that three attempted liquidations left 100 shares unchanged. An invalid release date quarantined the instrument. A storage operation returning false left a separate warning that blocked the sale even after transient restrictions were cleared. A valid snapshot copied under a different account key triggered an account-wide block. A subsequent fixture retained the bad-date check after adding another stock allocation. These tests establish the block on the affected position. They do not demonstrate recovery after the storage service returns.
