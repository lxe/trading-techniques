# Historical same-clock movement buffers

**implemented**

The mirror loaded daily data and prior minute bars separately, excluding the active session from historical movement estimates. It retained up to twenty absolute open-to-checkpoint returns per clock time. A decision needed ten observations and averaged available ten-, fourteen- and twenty-observation means. An earlier observation could stand in for a missing minute, making age and early-close handling important replication choices.
