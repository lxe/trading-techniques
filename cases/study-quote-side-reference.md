# Selecting a fill reference for normal, locked and missing quotes

**regression**

The decimal broker and Zig implementation both recognize a positive locked equity quote. The Python regression fixture sets trade price to 100.05 and both quote sides to 100.00. This is a model convention. The test does not establish that real orders at the quoted size would execute.
