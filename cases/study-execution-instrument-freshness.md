# Changing only the timestamp of an inverse instrument

**regression**

The earlier entry check accepted a subscribed inverse instrument with a positive price. The revision checks data availability, trading status and a 15-minute bar-age limit when the session date is available. A regression fixture holds a downside signal and the inverse price of 35 fixed. It expects no order at 10:00 Monday using Friday’s 15:59 observation, then a single positive order with a Monday 09:59 observation. This tests entry eligibility using a bar. It does not establish executable depth or a fill price.
