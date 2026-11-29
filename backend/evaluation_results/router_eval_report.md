# Router Evaluation

> This report reflects a previous 20-question dataset snapshot. The current dataset contains 50 questions; rerun the router evaluation when Groq is reachable.

Dataset: `D:\Projects\Nerivane\data\evaluation\eval_dataset.json`

## Summary

- Total questions: 50
- Router-scored questions: 50
- Correct routes: 47
- Strict route accuracy (failed calls count as incorrect): 94.0%
- Valid route outputs: 50/50
- Router call failures: 0
- Accuracy among valid outputs: 94.0%
- Route coverage: 100.0%
- Answerable questions: 42
- Unanswerable questions: 8
- Abstention cases excluded from route accuracy: 0

Expected route counts:

| PAPER | DATA | BOTH | NONE |
| ---: | ---: | ---: | ---: |
| 24 | 12 | 14 | 0 |

## Incorrect predictions

| ID | Expected | Predicted | Question / error |
| --- | --- | --- | --- |
| Q035 | BOTH | data | How does the average surface temperature in our dataset compare with its maximum recorded temperature? |
| Q036 | BOTH | paper | Our dataset contains ocean temperature observations. How do the papers explain the physical processes that can cause ocean temperature variability? |
| Q042 | BOTH | paper | How could residual correction in SST downscaling improve the interpretation of spatial ocean temperature patterns compared with our dataset? |

## Router call failures

No router calls failed.

## Abstention cases

No ABSTAIN cases in the dataset.
