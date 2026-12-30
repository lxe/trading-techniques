# Partitioning prepared arrays for a parameter sweep

**implemented**

A replay engine kept up to 24 daily weight entries and 16 entries each for intraday features and executable quote arrays. The feature key used two schedule fields. The quote key added signal lag and separate delays for liquidation and rebalancing. A fixed sweep warmed each distinct checkpoint offset before the process pool started. Preparation took 1.38 seconds for a 9,216-setting workload. The measurement covers aggregate setup with that grid. It does not isolate the cache policy. The regression suite included a changed offset between two requests for the same session prefix.
