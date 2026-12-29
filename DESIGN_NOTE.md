# Design decision

The grade scale is centralized in `grade_for()` so grade thresholds can be changed in one place. The pass rule is separate because every subject must have at least 40 marks, even when the average is higher.
