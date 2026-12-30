# Market residual ranking and a second factor

**mixed**

L134 → L208. The initial monthly ranking used 12 positions. The later implementation retained ten positions with a top-20 retention band. It estimated market beta over 126 aligned returns, skipped the newest five returns for the regression and ranked 90-day cumulative residual paths by annualized slope times R². A later sector-factor variant lost 0.060 Sharpe in the unlevered margin test. A three-name sector limit gained 0.003 at base cost but lost 0.006 at double cost. These comparisons leave the simpler ranker as the project baseline.
