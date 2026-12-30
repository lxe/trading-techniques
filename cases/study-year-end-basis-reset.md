# Two contract marks across a year boundary

**regression**

A synthetic long and short fixture expects two annual marks, combined first-year income of 27, subsequent income of 3 and total income of 30. Both loops update the stored price after recognition. The chart builder supplies year-end prices to lot replay. Missing or nonpositive prices are skipped by the inspected routine, so the fixture cannot establish complete mark coverage. The capture retains a last observed price for each year without proving that each observation came from the required close.
