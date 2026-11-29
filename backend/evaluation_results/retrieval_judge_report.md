# LLM-as-a-Judge Retrieval Evaluation

Dataset: `D:\Projects\Nerivane\data\evaluation\eval_dataset.json`

## Configuration

- Retrieval method: Hybrid (dense + BM25 with reciprocal-rank fusion)
- Reranking: Enabled
- Retrieval top K: 5
- Judge model: `openai/gpt-oss-120b`
- Judge prompt version: `relevance_judge_v1`
- Total questions: 50
- Eligible PAPER/BOTH questions: 34
- Evaluated questions: 33
- Failed or incomplete questions: 1
- Excluded questions: 16
- Cached chunk judgments reused: 0
- New chunk judgments: 165
- Judgment cache: `D:\Projects\Nerivane\backend\evaluation_results\retrieval_judgments_cache.json`

## Aggregate metrics

Precision@K treats scores >= 2 as relevant and divides by configured K (5). MRR@K uses the first score >= 2. nDCG@K uses graded gains 0-3. HitRate@K is 1 when any chunk scores >= 2.

| Precision@K | MRR@K | nDCG@K | HitRate@K |
| ---: | ---: | ---: | ---: |
| 0.303 | 0.520 | 0.766 | 0.576 |

## Summary

- Mixed result: 30% of top-K positions are judged relevant (score >= 2) on average.
- The first-ranked chunks have higher average relevance than the last-ranked chunks.
- These are LLM-judge estimates; review rationales and sample judgments before using them as release gates.

## Per-question results

### Q001 — paper

What is the role of the Pacific subtropical high in influencing ENSO variability?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2519729118::chunk::5` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | The chunk discusses ENSO mechanisms and the Pacific Meridional Mode but does not mention the Pacific subtropical high or its influence on ENSO variability. |
| 2 | `https://openalex.org/W4285038050::chunk::15` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 1 | The passage mentions the western North Pacific subtropical high (WNPSH) and its relationship with ENSO, noting lagged effects, but it emphasizes ENSO influencing the high rather than the high influencing ENSO variability, providing only limited relevance. |
| 3 | `https://openalex.org/W4285038050::chunk::14` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 0 | The excerpt discusses the Siberian High and its link to ENSO, with no mention of the Pacific subtropical high. |
| 4 | `https://openalex.org/W2519729118::chunk::14` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | This chunk addresses ENSO mechanisms and extratropical influences but does not refer to the Pacific subtropical high or its role in ENSO variability. |
| 5 | `https://openalex.org/W4322766196::chunk::30` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | The text focuses on ecosystem responses to ENSO and contains no reference to the Pacific subtropical high or its role in ENSO variability. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.631, HitRate@K=0.000.

### Q002 — paper

What is the main objective of the Neptune global ocean subseasonal prediction study?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W18131969::chunk::121` | World Ocean Atlas 2023, Volume 1: Temperature | 0 | Content describes objective analysis methods for ocean data, but does not reference the Neptune subseasonal prediction study. |
| 2 | `https://openalex.org/W18131969::chunk::40` | World Ocean Atlas 2023, Volume 1: Temperature | 0 | The text discusses the World Ocean Atlas and NOAA grant support, with no mention of the Neptune global ocean subseasonal prediction study or its objectives. |
| 3 | `https://openalex.org/W4285038050::chunk::5` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 0 | The excerpt focuses on ENSO nonlinearity and prediction, unrelated to the Neptune global ocean subseasonal prediction study. |
| 4 | `https://openalex.org/W4296105810::chunk::66` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 0 | Describes reconstruction of temperature and salinity profiles in the South China Sea; no connection to the Neptune study. |
| 5 | `https://openalex.org/W2111664721::chunk::52` | Temperature stabilization, ocean heat uptake and radiative forcing overshoot profiles | 0 | Discusses climate sensitivity and heat uptake, not the Neptune global ocean subseasonal prediction study. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.000, HitRate@K=0.000.

### Q003 — paper

What problem does residual correction address in SST downscaling?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2380399125::chunk::30` | Fast and slow responses of Southern Ocean sea surface temperature to SAM in coupled climate models | 2 | This chunk also references a residual noise term ε and discusses the need to account for it, implying that residual correction addresses unmodelled variability in SST downscaling. |
| 2 | `https://openalex.org/W2380399125::chunk::31` | Fast and slow responses of Southern Ocean sea surface temperature to SAM in coupled climate models | 2 | The excerpt introduces a residual term ε in the SST regression model, indicating that residual correction is used to capture residual noise not explained by the linear SAM forcing, directly addressing a modeling problem. |
| 3 | `https://openalex.org/W2947357264::chunk::97` | The Southern Ocean Sea Surface Temperature Response to Ozone Depletion: A Multimodel Comparison | 0 | The text focuses on ozone depletion and SST response, with no reference to residual correction or downscaling. |
| 4 | `https://openalex.org/W2121359941::chunk::21` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 1 | The chunk discusses SST anomaly scaling and its linearity assumptions, but it does not mention residual correction or the specific problem it solves in downscaling. |
| 5 | `https://openalex.org/W2121359941::chunk::82` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 0 | The passage describes multidecadal SST anomalies and their climatic impacts, without any mention of residual correction. |

Metrics: Precision@K=0.400, MRR@K=1.000, nDCG@K=0.987, HitRate@K=1.000.

### Q004 — paper

Which ocean and atmospheric variables are discussed in the context of ENSO changes under global warming?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4317397790::chunk::5` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 0 | Discusses ENSO mechanisms related to volcanic eruptions but does not mention ocean or atmospheric variables in the context of ENSO changes under global warming. |
| 2 | `https://openalex.org/W2092718273::chunk::26` | The ENSO phenomenon: theory and mechanisms | 0 | Describes general ENSO theory and variables like SST, wind, thermocline, but lacks any link to global warming. |
| 3 | `https://openalex.org/W2092718273::chunk::17` | The ENSO phenomenon: theory and mechanisms | 0 | Mentions wind stress and sea‑surface temperature variations in ENSO, yet provides no discussion of global warming. |
| 4 | `https://openalex.org/W2519729118::chunk::39` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | Focuses on ENSO response to Pacific Meridional Mode and surface heat flux, without reference to global warming. |
| 5 | `https://openalex.org/W4322766196::chunk::15` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | Examines ecosystem response to ENSO, mentioning thermocline, nutricline, SST, but does not address global warming. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.000, HitRate@K=0.000.

### Q005 — paper

Explain the Bjerknes feedback mechanism in the context of ENSO.

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4317397790::chunk::21` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 1 | References the Bjerknes feedback as a process that amplifies El Niño‑like conditions after volcanic eruptions, but provides no explanation of the feedback itself. |
| 2 | `https://openalex.org/W4317397790::chunk::19` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 1 | Notes that the Bjerknes feedback amplifies a volcanic‑induced El Niño response, yet offers no direct description of the feedback mechanism. |
| 3 | `https://openalex.org/W2519729118::chunk::60` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 1 | Mentions the Bjerknes feedback being removed in an experiment, indicating its importance, but does not explain the feedback itself. |
| 4 | `https://openalex.org/W2519729118::chunk::22` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 1 | Only briefly mentions the Bjerknes feedback as one of several ENSO mechanisms without describing how it works, offering minimal useful information for explaining the feedback. |
| 5 | `https://openalex.org/W2092718273::chunk::73` | The ENSO phenomenon: theory and mechanisms | 1 | Discusses ENSO feedbacks in the context of delayed oscillator theory but does not explicitly describe the Bjerknes feedback mechanism. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=1.000, HitRate@K=0.000.

### Q006 — paper

What is the delayed oscillator mechanism associated with ENSO?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::73` | The ENSO phenomenon: theory and mechanisms | 3 | The chunk explicitly defines the delayed oscillator mechanism (also called the sub‑surface memory paradigm), mentions its delayed negative feedback, boundary wave reflections, and distinguishes it from other ENSO oscillators, directly answering the question. |
| 2 | `https://openalex.org/W2092718273::chunk::54` | The ENSO phenomenon: theory and mechanisms | 2 | Mentions versions of the delayed oscillator model and cites key studies, indicating relevance, but provides no substantive description of the mechanism itself. |
| 3 | `https://openalex.org/W2157933343::chunk::2` | Mechanisms of Seasonal – ENSO Interaction | 2 | References idealized delayed oscillator ENSO models and seasonal forcing, showing relevance to the mechanism, though details are minimal. |
| 4 | `https://openalex.org/W2157933343::chunk::4` | Mechanisms of Seasonal – ENSO Interaction | 1 | Only a vague reference to ENSO being modeled as a nonlinear oscillator forced by the seasonal cycle; it does not describe the delayed oscillator mechanism. |
| 5 | `https://openalex.org/W4322766196::chunk::144` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | Discusses ecosystem responses to ENSO with no mention of the delayed oscillator mechanism. |

Metrics: Precision@K=0.600, MRR@K=1.000, nDCG@K=1.000, HitRate@K=1.000.

### Q007 — paper

What is the recharge-discharge oscillator theory of ENSO?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::74` | The ENSO phenomenon: theory and mechanisms | 2 | Lists the recharge/discharge oscillator among ENSO oscillators and notes it will be described elsewhere, confirming relevance but without detailed exposition. |
| 2 | `https://openalex.org/W2092718273::chunk::78` | The ENSO phenomenon: theory and mechanisms | 3 | The chunk explicitly defines the recharge/discharge oscillator view, describing its mechanism (collective Kelvin and Rossby waves, thermocline slope changes) and thus directly answers the question. |
| 3 | `https://openalex.org/W2519729118::chunk::13` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 2 | References the "discharge–recharge" paradigm and cites Jin (1997), indicating relevance to the theory, but provides no substantive description of the mechanism. |
| 4 | `https://openalex.org/W2157933343::chunk::4` | Mechanisms of Seasonal – ENSO Interaction | 1 | Contains fragmented text about ENSO seasonal interaction and cites Jin et al., but lacks a clear explanation of the recharge‑discharge oscillator. |
| 5 | `https://openalex.org/W2157933343::chunk::5` | Mechanisms of Seasonal – ENSO Interaction | 1 | Only mentions a generic ENSO oscillator and nonlinear resonance; it does not discuss the recharge‑discharge concept, offering minimal useful information. |

Metrics: Precision@K=0.600, MRR@K=1.000, nDCG@K=0.868, HitRate@K=1.000.

### Q008 — paper

How is the Eastern Pacific subtropical high connected to ENSO variability?

Status: **judgment_failed**

Error: `OpenAIConnectionError: Connection error.`

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4285038050::chunk::15` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | N/A | OpenAIConnectionError: Connection error. |
| 2 | `https://openalex.org/W4322766196::chunk::64` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | N/A | OpenAIConnectionError: Connection error. |
| 3 | `https://openalex.org/W2519729118::chunk::5` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | N/A | OpenAIConnectionError: Connection error. |
| 4 | `https://openalex.org/W4322766196::chunk::58` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | N/A | OpenAIConnectionError: Connection error. |
| 5 | `https://openalex.org/W2092718273::chunk::17` | The ENSO phenomenon: theory and mechanisms | N/A | OpenAIConnectionError: Connection error. |

### Q009 — paper

How do the Bjerknes feedback and delayed oscillator mechanisms complement each other in explaining ENSO?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::73` | The ENSO phenomenon: theory and mechanisms | 1 | Focuses on the delayed oscillator concept without mentioning the Bjerknes feedback, thus only slightly relevant. |
| 2 | `https://openalex.org/W2092718273::chunk::74` | The ENSO phenomenon: theory and mechanisms | 1 | Describes the classical delayed oscillator but does not address the Bjerknes feedback, offering limited relevance to the combined explanation. |
| 3 | `https://openalex.org/W4317397790::chunk::19` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 1 | Mentions the Bjerknes feedback but does not discuss the delayed oscillator, so only slightly relevant to the question about their complementarity. |
| 4 | `https://openalex.org/W4317397790::chunk::27` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 1 | Discusses the Bjerknes feedback in ENSO experiments but lacks any discussion of the delayed oscillator mechanism. |
| 5 | `https://openalex.org/W2519729118::chunk::60` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 1 | References the Bjerknes feedback in an experimental context but provides no information on the delayed oscillator mechanism. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=1.000, HitRate@K=0.000.

### Q010 — paper

What relationship does the global warming study discuss between warming and ENSO behavior?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4317397790::chunk::65` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 2 | The chunk explicitly discusses how increasing greenhouse gas concentrations (global warming) are linked to an El Niño-like response, directly addressing the relationship between warming and ENSO behavior. |
| 2 | `https://openalex.org/W45555295::chunk::26` | Relationships Between Indian Ocean Sea Surface Temperature and the Rainfall of Sri Lanka | 1 | Mentions greenhouse warming as a possible factor in increased ENSO frequency, but does not explicitly discuss the warming‑ENSO relationship. |
| 3 | `https://openalex.org/W2092718273::chunk::49` | The ENSO phenomenon: theory and mechanisms | 0 | Provides general ENSO theory without any reference to warming or its impact on ENSO. |
| 4 | `https://openalex.org/W4322766196::chunk::148` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 1 | The text mentions ENSO and climate change but does not provide a specific discussion of how warming influences ENSO behavior. |
| 5 | `https://openalex.org/W4317397790::chunk::26` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 0 | Describes model performance for ENSO but contains no discussion of the relationship between global warming and ENSO. |

Metrics: Precision@K=0.200, MRR@K=1.000, nDCG@K=0.983, HitRate@K=1.000.

### Q011 — paper

Compare the Neptune subseasonal prediction study with the SST residual correction study in terms of their research objectives.

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2432781668::chunk::6` | The Footprint of the Inter-decadal Pacific Oscillation in Indian Ocean Sea Surface Temperatures | 0 | The chunk examines the Inter-decadal Pacific Oscillation's impact on Indian Ocean SSTs, which is unrelated to the Neptune subseasonal prediction study or an SST residual correction study. |
| 2 | `https://openalex.org/W4317397790::chunk::40` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 0 | The chunk focuses on ENSO response to volcanic eruptions and SST anomalies, not on the Neptune subseasonal prediction study or an SST residual correction study. |
| 3 | `https://openalex.org/W2380399125::chunk::31` | Fast and slow responses of Southern Ocean sea surface temperature to SAM in coupled climate models | 0 | Although it references a residual term in an SST response model, the chunk does not address the specific SST residual correction study or the Neptune subseasonal prediction study. |
| 4 | `https://openalex.org/W2519729118::chunk::27` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | The chunk describes modeling ENSO responses and the Pacific Meridional Mode, with no mention of Neptune subseasonal prediction or SST residual correction objectives. |
| 5 | `https://openalex.org/W4296105810::chunk::14` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 0 | The chunk discusses reconstruction of ocean temperature and salinity profiles using satellite data, unrelated to the Neptune subseasonal prediction study or an SST residual correction study. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.000, HitRate@K=0.000.

### Q012 — paper

How do ocean-atmosphere interactions contribute to understanding global ocean temperature variability?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W18131969::chunk::66` | World Ocean Atlas 2023, Volume 1: Temperature | 2 | It mentions interannual and multi‑decadal variability of water‑mass properties linked to atmospheric modes such as NAO and ENSO, providing useful information on how ocean‑atmosphere coupling influences temperature variability. |
| 2 | `https://openalex.org/W2152924068::chunk::125` | Recent summer precipitation trends in the Greater Horn of Africa and the emerging role of Indian Ocean sea surface temperature | 1 | The text focuses on precipitation trends and drought in Africa and only briefly mentions Indian Ocean SST, offering minimal insight into ocean‑atmosphere interactions relevant to global temperature variability. |
| 3 | `https://openalex.org/W2092718273::chunk::39` | The ENSO phenomenon: theory and mechanisms | 3 | The passage explains the ENSO mechanism, detailing how sea‑surface temperature anomalies interact with winds and affect thermocline, upwelling, and currents, directly illustrating ocean‑atmosphere interactions that drive global ocean temperature variability. |
| 4 | `https://openalex.org/W2044373456::chunk::9` | The impact of decadal‐scale Indian Ocean sea surface temperature anomalies on Sahelian rainfall and the North Atlantic Oscillation | 2 | It discusses Indian Ocean SST anomalies influencing atmospheric patterns (NAO) and decadal variability, showing a link between ocean‑atmosphere coupling and temperature changes, thus providing relevant but not exhaustive information. |
| 5 | `https://openalex.org/W2906924529::chunk::8` | Unsupervised Clustering of Southern Ocean Argo Float Temperature Profiles | 1 | The chunk discusses spatial temperature variability in the Southern Ocean but does not address ocean‑atmosphere interactions, offering only limited relevance to the question. |

Metrics: Precision@K=0.600, MRR@K=1.000, nDCG@K=0.786, HitRate@K=1.000.

### Q021 — paper

What is the primary purpose of global ocean temperature observations in climate research?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W18131969::chunk::40` | World Ocean Atlas 2023, Volume 1: Temperature | 2 | Explains that the World Ocean Atlas provides research-quality temperature databases for climate analysis, indicating the purpose of observations in climate research. |
| 2 | `https://openalex.org/W4399922719::chunk::1` | CODC-v1: a quality-controlled and bias-corrected ocean temperature profile database from 1940–2023 | 2 | States that high-quality ocean in situ temperature observations are fundamental for ocean and climate research, directly linking observations to their primary climate purpose. |
| 3 | `https://openalex.org/W4399922719::chunk::22` | CODC-v1: a quality-controlled and bias-corrected ocean temperature profile database from 1940–2023 | 2 | Mentions that high-quality ocean temperature profiles are fundamental for ocean and climate research, indicating the observations support climate studies, which is relevant to the primary purpose. |
| 4 | `https://openalex.org/W2109960092::chunk::12` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 2 | Describes using ocean temperature observations to compare climate models with reality, showing a key use of the data in climate research. |
| 5 | `https://openalex.org/W2111664721::chunk::1` | Temperature stabilization, ocean heat uptake and radiative forcing overshoot profiles | 1 | Discusses ocean heat uptake and its role in radiative forcing, touching on why ocean temperature matters, but does not directly address the overarching purpose of global observations. |

Metrics: Precision@K=0.800, MRR@K=1.000, nDCG@K=1.000, HitRate@K=1.000.

### Q022 — paper

Why is subseasonal ocean prediction important?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4285038050::chunk::5` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 3 | Explicitly links subseasonal‑interannual climate prediction to disaster prevention and mitigation, directly addressing why subseasonal ocean prediction is important. |
| 2 | `https://openalex.org/W2906924529::chunk::4` | Unsupervised Clustering of Southern Ocean Argo Float Temperature Profiles | 1 | Mentions the Southern Ocean's role in the climate system but provides no information about the importance of subseasonal ocean prediction. |
| 3 | `https://openalex.org/W4296105810::chunk::66` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | Describes using reconstructed temperature‑salinity fields to initialize ocean models, implying relevance to prediction, but does not explain why subseasonal prediction is important. |
| 4 | `https://openalex.org/W2092718273::chunk::78` | The ENSO phenomenon: theory and mechanisms | 0 | Discusses ENSO mechanisms and ocean wave adjustments without reference to prediction or its importance. |
| 5 | `https://openalex.org/W4321092751::chunk::10` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 1 | States that ocean temperature profiles are essential for real‑time monitoring and forecasting, yet does not specifically address the importance of subseasonal ocean prediction. |

Metrics: Precision@K=0.200, MRR@K=1.000, nDCG@K=0.995, HitRate@K=1.000.

### Q023 — paper

Why is spatial downscaling useful for sea surface temperature data?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2121359941::chunk::18` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 1 | Mentions SST datasets and their spatial resolution but does not discuss spatial downscaling or its benefits, offering only minimal contextual relevance. |
| 2 | `https://openalex.org/W2109960092::chunk::13` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 0 | Discusses historical preference for SST observations over marine air temperatures without addressing spatial resolution or downscaling benefits. |
| 3 | `https://openalex.org/W4296105810::chunk::8` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 2 | Notes that SST observations have low spatial resolution, implying a need for higher‑resolution products, which is a useful reason for applying spatial downscaling. |
| 4 | `https://openalex.org/W2141017979::chunk::10` | Quantifying the clear-sky temperature inversion frequency and strength over the Arctic Ocean during summer and winter seasons from AIRS profiles | 0 | Focuses on Arctic temperature inversions and satellite channels unrelated to sea surface temperature or spatial downscaling. |
| 5 | `https://openalex.org/W2109960092::chunk::40` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 2 | Describes the limitations of coarse 5°×5° SST grids and how they affect analyses, providing relevant insight into why finer‑scale (downscaled) SST data would be valuable. |

Metrics: Precision@K=0.400, MRR@K=0.333, nDCG@K=0.679, HitRate@K=1.000.

### Q024 — paper

What is the significance of thermocline variations in ENSO dynamics?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::42` | The ENSO phenomenon: theory and mechanisms | 3 | It directly explains the thermocline feedback mechanism, describing how a sloping thermocline interacts with SST perturbations, which is central to understanding the significance of thermocline variations in ENSO. |
| 2 | `https://openalex.org/W2092718273::chunk::48` | The ENSO phenomenon: theory and mechanisms | 3 | The chunk explains how thermocline deviation (h) is incorporated into ENSO models and how shallow or deep thermocline states affect temperature saturation, directly addressing the role of thermocline variations in ENSO dynamics. |
| 3 | `https://openalex.org/W2519729118::chunk::115` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 2 | It discusses thermocline–SST feedbacks and how variations in thermocline behavior influence different ENSO event types, providing useful but limited insight into the significance of thermocline changes. |
| 4 | `https://openalex.org/W2519729118::chunk::113` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 2 | The passage describes the dependence of ENSO nonlinearities on thermocline depth and parameterization, offering relevant information on how thermocline variations affect ENSO behavior. |
| 5 | `https://openalex.org/W4322766196::chunk::147` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | The text focuses on ecosystem responses and does not address thermocline variations or their role in ENSO dynamics. |

Metrics: Precision@K=0.800, MRR@K=1.000, nDCG@K=1.000, HitRate@K=1.000.

### Q025 — paper

How can changes in atmospheric circulation influence Pacific Ocean conditions?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4317397790::chunk::5` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 2 | Describes how atmospheric perturbations from volcanic aerosols can alter ENSO and produce temperature anomalies in the equatorial Pacific, offering useful but indirect insight into atmospheric‑ocean coupling. |
| 2 | `https://openalex.org/W2432781668::chunk::3` | The Footprint of the Inter-decadal Pacific Oscillation in Indian Ocean Sea Surface Temperatures | 1 | Mentions the IPO (a Pacific mode) but focuses on its impact on Indian Ocean SSTs; provides minimal information about atmospheric circulation effects on the Pacific itself. |
| 3 | `https://openalex.org/W2092718273::chunk::39` | The ENSO phenomenon: theory and mechanisms | 3 | Explains how wind anomalies (atmospheric circulation) modify wind stress, thermocline slope, upwelling, and mixed‑layer currents, directly linking atmospheric changes to Pacific Ocean conditions. |
| 4 | `https://openalex.org/W2519729118::chunk::12` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 3 | Details mechanisms whereby mid‑latitude atmospheric variability (via the Pacific Meridional Mode) forces wind stress anomalies that generate Kelvin waves and thermocline changes, directly showing atmospheric circulation influencing Pacific conditions. |
| 5 | `https://openalex.org/W4399922719::chunk::5` | CODC-v1: a quality-controlled and bias-corrected ocean temperature profile database from 1940–2023 | 0 | Describes a temperature profile database and climate‑impact context without any discussion of atmospheric circulation or its effect on Pacific Ocean conditions. |

Metrics: Precision@K=0.600, MRR@K=1.000, nDCG@K=0.760, HitRate@K=1.000.

### Q026 — paper

What is the difference between sea surface temperature prediction and SST downscaling?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2121359941::chunk::37` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 0 | The passage describes multidecadal SST changes and model experiments, without addressing prediction methods or downscaling techniques. |
| 2 | `https://openalex.org/W2121359941::chunk::25` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 0 | This text mentions SST data reliability and patterns, but does not cover the concepts of prediction or downscaling. |
| 3 | `https://openalex.org/W4296105810::chunk::28` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 0 | The excerpt details inversion methods using SST and SSH, lacking any discussion of SST prediction versus downscaling. |
| 4 | `https://openalex.org/W2044373456::chunk::12` | The impact of decadal‐scale Indian Ocean sea surface temperature anomalies on Sahelian rainfall and the North Atlantic Oscillation | 0 | The text discusses decadal SST anomalies and model responses, but provides no information on sea surface temperature prediction versus SST downscaling. |
| 5 | `https://openalex.org/W4296105810::chunk::12` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 0 | Content focuses on reconstructing temperature profiles from satellite data, not on differentiating SST prediction from downscaling. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.000, HitRate@K=0.000.

### Q027 — paper

What role does upper-ocean heat content play in ENSO development?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::39` | The ENSO phenomenon: theory and mechanisms | 2 | Discusses how heating in the upper ocean (mixed layer) influences wind anomalies, thermocline slope, and upwelling, linking upper‑ocean processes to ENSO dynamics, though it does not explicitly mention heat content. |
| 2 | `https://openalex.org/W2519729118::chunk::5` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | Mentions ocean dynamics in ENSO but provides no information about upper‑ocean heat content or its role. |
| 3 | `https://openalex.org/W2092718273::chunk::26` | The ENSO phenomenon: theory and mechanisms | 3 | Explicitly describes the mixed‑layer depth, heat fluxes (Qoa, Qb) into the upper ocean, and how these affect temperature, directly addressing the role of upper‑ocean heat content in ENSO development. |
| 4 | `https://openalex.org/W2519729118::chunk::117` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | Focuses on wind stress, thermocline‑SST interactions, and stochastic forcing without addressing upper‑ocean heat content. |
| 5 | `https://openalex.org/W4285038050::chunk::14` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 0 | Discusses ENSO complexity and external triggers but does not mention upper‑ocean heat content. |

Metrics: Precision@K=0.400, MRR@K=1.000, nDCG@K=0.731, HitRate@K=1.000.

### Q028 — paper

How can global warming affect the background conditions under which ENSO occurs?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4317397790::chunk::65` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 2 | The text addresses how increasing greenhouse gas concentrations (global warming) may affect ENSO responses and background temperature gradients, providing useful information on the question. |
| 2 | `https://openalex.org/W2519729118::chunk::14` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 0 | The chunk discusses ENSO mechanisms and meridional mode influences but does not mention global warming or how it alters background conditions for ENSO. |
| 3 | `https://openalex.org/W2092718273::chunk::57` | The ENSO phenomenon: theory and mechanisms | 1 | It describes the concept of a background state for ENSO and time‑dependent background conditions, but does not connect these ideas to global warming. |
| 4 | `https://openalex.org/W2092718273::chunk::39` | The ENSO phenomenon: theory and mechanisms | 0 | This excerpt explains basic ENSO theory (SST, wind stress, thermocline) without any reference to global warming or changes in background state. |
| 5 | `https://openalex.org/W4322766196::chunk::15` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | The passage focuses on ecosystem impacts of ENSO‑related thermocline changes and does not discuss global warming or background ENSO conditions. |

Metrics: Precision@K=0.200, MRR@K=1.000, nDCG@K=0.964, HitRate@K=1.000.

### Q029 — paper

What is the purpose of residual learning in a corrective downscaling approach?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4321092751::chunk::90` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 0 | The passage focuses on quality control checks for ocean temperature profiles and does not address residual learning or downscaling methods. |
| 2 | `https://openalex.org/W4321092751::chunk::46` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 0 | Content relates to benchmarking QC flags for profiles; it does not cover residual learning or corrective downscaling. |
| 3 | `https://openalex.org/W2906924529::chunk::6` | Unsupervised Clustering of Southern Ocean Argo Float Temperature Profiles | 0 | The snippet describes unsupervised clustering of Argo float data and does not refer to residual learning or downscaling techniques. |
| 4 | `https://openalex.org/W18131969::chunk::132` | World Ocean Atlas 2023, Volume 1: Temperature | 0 | The text discusses temperature analysis and Fourier components, with no mention of residual learning or corrective downscaling. |
| 5 | `https://openalex.org/W2380399125::chunk::30` | Fast and slow responses of Southern Ocean sea surface temperature to SAM in coupled climate models | 0 | While it mentions residual noise, the excerpt is about Southern Ocean SST response to SAM and lacks any discussion of residual learning in a corrective downscaling context. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.000, HitRate@K=0.000.

### Q030 — paper

How are ocean observations useful for evaluating ocean prediction systems?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W18131969::chunk::34` | World Ocean Atlas 2023, Volume 1: Temperature | 3 | Explicitly states that oceanographic analyses are used for verification of numerical simulations and as "sea truth" for models, directly addressing how observations evaluate ocean prediction systems. |
| 2 | `https://openalex.org/W4321092751::chunk::10` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 2 | Describes ocean temperature profile observations as essential for monitoring, forecasting, and coupled atmosphere‑ocean models, indicating their role in assessing prediction performance. |
| 3 | `https://openalex.org/W4296105810::chunk::66` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 2 | Discusses using reconstructed temperature‑salinity fields as initial conditions or pseudo‑observations for ocean model reanalysis and prediction, showing relevance to evaluation of prediction systems. |
| 4 | `https://openalex.org/W4321092751::chunk::11` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 2 | Mentions that ocean temperature observations are used in climate applications such as decadal forecasting and hindcast reanalyses, which involve evaluating prediction systems, providing useful but not detailed information. |
| 5 | `https://openalex.org/W4399922719::chunk::5` | CODC-v1: a quality-controlled and bias-corrected ocean temperature profile database from 1940–2023 | 1 | Focuses on the importance of high‑quality observations for detecting climate change and monitoring variability, with only indirect relevance to evaluating prediction systems. |

Metrics: Precision@K=0.800, MRR@K=1.000, nDCG@K=1.000, HitRate@K=1.000.

### Q035 — both

How does the average surface temperature in our dataset compare with its maximum recorded temperature?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2109960092::chunk::13` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 1 | Discusses blended surface temperature records but provides no specific average or maximum values for the dataset, offering only general context. |
| 2 | `https://openalex.org/W2111664721::chunk::60` | Temperature stabilization, ocean heat uptake and radiative forcing overshoot profiles | 1 | References global average surface temperature and a maximum overshoot in a model scenario, but does not give the dataset's average or its recorded maximum. |
| 3 | `https://openalex.org/W4296105810::chunk::21` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | Describes a temperature dataset (WOA18) with annual and monthly averages but does not provide the dataset's average surface temperature or its maximum recorded value. |
| 4 | `https://openalex.org/W2109960092::chunk::60` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 1 | Focuses on methodological issues in combining temperature data; no quantitative comparison of average and maximum temperatures is presented. |
| 5 | `https://openalex.org/W2138641539::chunk::34` | Near-surface profiles of aerosol number concentration and temperature over the Arctic Ocean | 1 | Mentions near‑surface temperature measurements but lacks any data on average versus maximum temperatures in the target dataset. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=1.000, HitRate@K=0.000.

### Q036 — both

Our dataset contains ocean temperature observations. How do the papers explain the physical processes that can cause ocean temperature variability?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4399922719::chunk::5` | CODC-v1: a quality-controlled and bias-corrected ocean temperature profile database from 1940–2023 | 1 | The chunk mentions ocean warming and variability monitoring but does not elaborate on the underlying physical processes, offering only minimal relevance. |
| 2 | `https://openalex.org/W2092718273::chunk::26` | The ENSO phenomenon: theory and mechanisms | 3 | The passage explicitly describes ocean processes that control sea‑surface temperature variations, including air‑sea heat exchange, mixing, advection, and thermocline dynamics, providing a clear explanation of the physical mechanisms. |
| 3 | `https://openalex.org/W2519729118::chunk::24` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 3 | This excerpt outlines the thermodynamic coupling in a model, presents the mixed‑layer temperature equation, and identifies net surface heat flux and ocean dynamics as drivers of temperature variability, directly explaining physical processes. |
| 4 | `https://openalex.org/W4296105810::chunk::22` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 0 | The text focuses on data reconstruction methods and sources, without describing any physical mechanisms behind ocean temperature variability. |
| 5 | `https://openalex.org/W2432781668::chunk::5` | The Footprint of the Inter-decadal Pacific Oscillation in Indian Ocean Sea Surface Temperatures | 2 | The chunk discusses decadal SST variability in the Indian Ocean and mentions proposed mechanisms and remote forcing (e.g., El Niño/La Niña), providing some insight into physical processes that can cause temperature changes, though it lacks detailed process description. |

Metrics: Precision@K=0.600, MRR@K=0.500, nDCG@K=0.755, HitRate@K=1.000.

### Q037 — both

How could the ENSO mechanisms described in our papers help interpret the temperature observations in our dataset?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::43` | The ENSO phenomenon: theory and mechanisms | 3 | Provides a detailed mechanistic link between ENSO wind anomalies, thermocline changes, and subsurface temperature variations, directly useful for interpreting temperature observations. |
| 2 | `https://openalex.org/W4322766196::chunk::152` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | Focuses on ecosystem responses to ENSO, offering no direct information on temperature mechanisms relevant to the dataset. |
| 3 | `https://openalex.org/W4317397790::chunk::65` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 1 | Mentions ENSO response to external forcings and temperature gradients, but focuses on model bias and volcanic eruptions rather than core ENSO mechanisms for temperature interpretation. |
| 4 | `https://openalex.org/W2519729118::chunk::7` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 2 | Describes ENSO mechanisms (linear/nonlinear responses) that can inform interpretation of temperature patterns, though without direct temperature details. |
| 5 | `https://openalex.org/W2092718273::chunk::87` | The ENSO phenomenon: theory and mechanisms | 2 | Outlines ENSO wave dynamics (Kelvin and Rossby) and seasonal phase-locking, providing useful background mechanisms for temperature analysis, though without explicit temperature details. |

Metrics: Precision@K=0.600, MRR@K=1.000, nDCG@K=0.920, HitRate@K=1.000.

### Q038 — both

How does the maximum temperature recorded in our dataset relate to the role of sea surface temperature in ENSO discussed in the papers?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::43` | The ENSO phenomenon: theory and mechanisms | 1 | Provides details on SST anomalies within ENSO dynamics, yet does not mention the dataset's maximum temperature, giving only slight relevance. |
| 2 | `https://openalex.org/W2092718273::chunk::22` | The ENSO phenomenon: theory and mechanisms | 1 | Describes the role of sea surface temperature in ENSO phenomena, but lacks any information about the maximum temperature in the dataset, offering limited relevance. |
| 3 | `https://openalex.org/W2109960092::chunk::13` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 1 | Discusses sea surface temperature observations and dataset blending, but does not mention the maximum temperature recorded or directly link SST to ENSO, providing only minimal relevance. |
| 4 | `https://openalex.org/W2152924068::chunk::23` | Recent summer precipitation trends in the Greater Horn of Africa and the emerging role of Indian Ocean sea surface temperature | 0 | Focuses on precipitation trends and Indian Ocean SST without reference to ENSO mechanisms or the dataset's maximum temperature, making it irrelevant. |
| 5 | `https://openalex.org/W2947357264::chunk::68` | The Southern Ocean Sea Surface Temperature Response to Ozone Depletion: A Multimodel Comparison | 0 | Addresses Southern Ocean SST response to ozone depletion, unrelated to ENSO or the dataset's maximum temperature, thus irrelevant. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=1.000, HitRate@K=0.000.

### Q039 — both

Compare the temperature information available in our dataset with the types of ocean temperature information discussed in the global ocean observations paper.

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2109960092::chunk::13` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 2 | Provides description of ocean temperature observations (sea surface temperature) and the rationale for using them, which is useful for understanding the types of ocean temperature information discussed in the global ocean observations paper, though it does not describe our dataset. |
| 2 | `https://openalex.org/W4399922719::chunk::1` | CODC-v1: a quality-controlled and bias-corrected ocean temperature profile database from 1940–2023 | 3 | Describes the CODC‑v1 database, including its extensive in‑situ subsurface temperature profiles, time span, and data sources, directly detailing the temperature information available in our dataset for comparison with the paper's ocean temperature categories. |
| 3 | `https://openalex.org/W2109960092::chunk::12` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 2 | Discusses various ocean temperature observation types (top few metres, incomplete data, blended SST) relevant to the paper's discussion of temperature information, but does not address our dataset. |
| 4 | `https://openalex.org/W2121359941::chunk::19` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 1 | Mainly mentions land surface temperature datasets and precipitation; contains minimal information about ocean temperature types, making it only slightly relevant. |
| 5 | `https://openalex.org/W2121359941::chunk::13` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 1 | Focuses on model experiments and multidecadal sea surface temperature changes; offers little detail on the categories of ocean temperature data needed for comparison with our dataset. |

Metrics: Precision@K=0.600, MRR@K=1.000, nDCG@K=0.868, HitRate@K=1.000.

### Q040 — both

How could subseasonal prediction methods discussed in the Neptune paper be evaluated using ocean temperature observations like ours?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4296105810::chunk::10` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | Covers satellite‑based reconstruction of subsurface temperature profiles, potentially useful for creating observation datasets for evaluation, yet it does not discuss subseasonal prediction or the Neptune methodology. |
| 2 | `https://openalex.org/W4296105810::chunk::66` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | Describes reconstruction of ocean temperature/salinity fields for model initialization or assimilation, offering a possible data source for evaluation, yet lacks any mention of subseasonal prediction methods or the Neptune study. |
| 3 | `https://openalex.org/W2109960092::chunk::17` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 1 | Explores blended air‑sea temperature comparisons between models and observations, which could be adapted for subseasonal forecast evaluation, but it does not reference the Neptune paper or subseasonal techniques. |
| 4 | `https://openalex.org/W2109960092::chunk::18` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 1 | Focuses on comparing climate model outputs with blended observational temperature records, which is conceptually similar to evaluating prediction skill, but provides no specific guidance on subseasonal methods or the Neptune paper. |
| 5 | `https://openalex.org/W4321092751::chunk::10` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 1 | Discusses benchmarking and quality control of ocean temperature profiles, which could inform the reliability of observations used to evaluate subseasonal prediction methods, but does not address subseasonal prediction or the Neptune paper directly. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=1.000, HitRate@K=0.000.

### Q041 — both

What is the relationship between the vertical temperature measurements in our dataset and the ocean heat content mechanisms discussed in the ENSO papers?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::29` | The ENSO phenomenon: theory and mechanisms | 2 | Provides equations and discussion of vertical temperature gradients, mixed‑layer heat flux, and thermocline depth, directly relating to ocean heat‑content mechanisms relevant to vertical temperature data. |
| 2 | `https://openalex.org/W2519729118::chunk::97` | Modeling the Mechanisms of Linear and Nonlinear ENSO Responses to the Pacific Meridional Mode | 2 | Discusses the link between thermocline depth and anomalous vertical temperature gradients, addressing mechanisms of ocean heat content pertinent to vertical temperature observations. |
| 3 | `https://openalex.org/W2092718273::chunk::39` | The ENSO phenomenon: theory and mechanisms | 1 | Mentions ENSO mechanisms such as thermocline slope and mixed‑layer processes, but does not discuss vertical temperature measurements directly, offering only limited relevance. |
| 4 | `https://openalex.org/W4322766196::chunk::93` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 1 | References upper‑ocean temperature anomalies during ENSO events, yet lacks detail on vertical temperature profiles or heat‑content mechanisms, providing minimal useful information. |
| 5 | `https://openalex.org/W4322766196::chunk::48` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 0 | Focuses on biological vertical distribution and light/oxygen influences, with no connection to ocean heat content or temperature measurements. |

Metrics: Precision@K=0.400, MRR@K=1.000, nDCG@K=1.000, HitRate@K=1.000.

### Q042 — both

How could residual correction in SST downscaling improve the interpretation of spatial ocean temperature patterns compared with our dataset?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2121359941::chunk::21` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 1 | Talks about scaling SST anomalies to improve realism, which touches on SST pattern handling, but does not address residual correction in downscaling. |
| 2 | `https://openalex.org/W2109960092::chunk::61` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 1 | Mentions adjustments to SST for better model‑observation comparison, which is loosely related to improving SST data interpretation, but does not discuss residual correction or downscaling. |
| 3 | `https://openalex.org/W18131969::chunk::105` | World Ocean Atlas 2023, Volume 1: Temperature | 0 | Focuses on temperature profiles and a thermal‑mass correction for salinity data; no mention of SST downscaling, residual correction, or pattern interpretation. |
| 4 | `https://openalex.org/W2121359941::chunk::102` | Climate impacts of recent multidecadal changes in Atlantic Ocean Sea Surface Temperature: a multimodel comparison | 1 | Discusses spatial SST forcing patterns and their climate impacts, offering some context for interpreting spatial temperature patterns, yet lacks any reference to residual correction or downscaling methods. |
| 5 | `https://openalex.org/W4321092751::chunk::40` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 0 | Describes quality‑control procedures for ocean temperature profiles; unrelated to residual correction or SST downscaling. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.967, HitRate@K=0.000.

### Q043 — both

What do our dataset's temperature measurements and the ENSO papers together suggest about the importance of observing ocean temperature at different depths?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W18131969::chunk::60` | World Ocean Atlas 2023, Volume 1: Temperature | 1 | Discusses historical practice of measuring at standard depth levels, indicating the relevance of depth observations, yet lacks any ENSO context. |
| 2 | `https://openalex.org/W4321092751::chunk::39` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 0 | Focuses on quality control of temperature profiles without discussing depth variability or ENSO, thus irrelevant to the question. |
| 3 | `https://openalex.org/W4296105810::chunk::35` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | Describes temperature profile differences at various depths, supporting the importance of depth observations, but does not reference ENSO literature. |
| 4 | `https://openalex.org/W4296105810::chunk::36` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | Provides data on temperature variability with depth, which is relevant to the dataset side of the question, but contains no information about ENSO papers. |
| 5 | `https://openalex.org/W4309400072::chunk::47` | Ocean depth–temperature profiles for operational oceanography from a shark-borne transmitter | 0 | Mentions various ocean observing systems but does not address temperature measurements at depth or ENSO, offering no useful information for the question. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.906, HitRate@K=0.000.

### Q044 — both

Can the temperature range in our dataset alone establish the effects of global warming discussed in the ENSO paper? Explain using the paper's context.

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W4285038050::chunk::13` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 1 | Describes ENSO cycle temperature changes and model evaluation with proxy data, but lacks any discussion of using a temperature‑range dataset by itself to assess global‑warming impacts. |
| 2 | `https://openalex.org/W4285038050::chunk::15` | Editorial: ENSO Nonlinearity and Complexity: Features, Mechanisms, Impacts and Prediction | 1 | Mentions ENSO‑related surface air temperature anomalies but does not discuss using a temperature‑range dataset alone to infer global‑warming effects, limiting its usefulness for the question. |
| 3 | `https://openalex.org/W4317397790::chunk::65` | Revisiting the Mechanisms of ENSO Response to Tropical Volcanic Eruptions | 2 | Discusses ENSO response to greenhouse‑gas‑induced warming, linearity assumptions, and temperature‑gradient changes, giving contextual information useful for evaluating whether a temperature range alone can capture global‑warming effects. |
| 4 | `https://openalex.org/W2109960092::chunk::60` | Robust comparison of climate models with observations using blended land air and ocean sea surface temperatures | 2 | Directly addresses the limitations of relying solely on global air temperature data (or temperature range) for detecting temperature change, providing relevant context for the question about establishing global‑warming effects from the dataset alone. |
| 5 | `https://openalex.org/W2092718273::chunk::49` | The ENSO phenomenon: theory and mechanisms | 1 | Provides general ENSO theory and SST anomaly information, yet offers no insight on dataset temperature range or its ability to establish global‑warming impacts. |

Metrics: Precision@K=0.400, MRR@K=0.333, nDCG@K=0.774, HitRate@K=1.000.

### Q045 — both

How do the observations in our dataset and the Neptune study differ in their ability to describe ocean conditions over time?

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2906924529::chunk::34` | Unsupervised Clustering of Southern Ocean Argo Float Temperature Profiles | 0 | The text focuses on clustering methodology for Argo profiles and does not address temporal description of ocean conditions nor any comparison with the Neptune study. |
| 2 | `https://openalex.org/W4322766196::chunk::85` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 1 | The chunk discusses observations and model time series of ocean ecosystem shifts, showing how observations describe conditions over time, but it does not mention the Neptune study, limiting its usefulness for the comparison asked. |
| 3 | `https://openalex.org/W18131969::chunk::89` | World Ocean Atlas 2023, Volume 1: Temperature | 1 | The excerpt mentions smoothed analyses of historical means and limited observations, indicating some capability to describe ocean conditions over time, but it provides no information about the Neptune study, making it only slightly relevant. |
| 4 | `https://openalex.org/W4321092751::chunk::127` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 0 | This chunk deals with quality‑control benchmarking for temperature profiles and does not discuss temporal description of ocean conditions or the Neptune study. |
| 5 | `https://openalex.org/W4296105810::chunk::17` | Reconstruction of ocean temperature and salinity profiles in the Northern South China Sea using satellite observations | 1 | It describes a dataset of temperature and salinity profiles spanning 1993‑2018, providing some insight into temporal coverage of observations, yet it lacks any reference to the Neptune study, so it offers only minimal relevance. |

Metrics: Precision@K=0.000, MRR@K=0.000, nDCG@K=0.712, HitRate@K=0.000.

### Q046 — both

Can our dataset be used to verify the delayed oscillator theory of ENSO? Explain what the papers say and what the data can establish.

Status: **completed**

| Rank | Chunk ID | Document title | Relevance (0–3) | Judge rationale |
| ---: | --- | --- | ---: | --- |
| 1 | `https://openalex.org/W2092718273::chunk::54` | The ENSO phenomenon: theory and mechanisms | 2 | Provides background on the delayed oscillator model of ENSO, which is useful for explaining what the papers say, though it does not address the dataset itself. |
| 2 | `https://openalex.org/W2092718273::chunk::73` | The ENSO phenomenon: theory and mechanisms | 2 | Describes the delayed oscillator mechanism and different ENSO oscillator types, giving useful theoretical context for the question, but lacks information on the dataset. |
| 3 | `https://openalex.org/W2157933343::chunk::4` | Mechanisms of Seasonal – ENSO Interaction | 2 | Mentions seasonal forcing and delayed oscillator theories within ENSO interaction literature, providing relevant theoretical insight though not dataset-specific. |
| 4 | `https://openalex.org/W4321092751::chunk::147` | Benchmarking of automatic quality control checks for ocean temperature profiles and recommendations for optimal sets | 2 | Focuses on quality control of ocean temperature profiles (e.g., Argo delayed mode data), offering information about data characteristics that can help assess whether the dataset can verify the delayed oscillator theory. |
| 5 | `https://openalex.org/W4322766196::chunk::30` | Mechanisms underlying the epipelagic ecosystem response to ENSO in the equatorial Pacific ocean | 1 | Discusses ENSO-related ecosystem responses and model comparisons but does not cover the delayed oscillator theory or dataset verification, offering only minimal relevance. |

Metrics: Precision@K=0.800, MRR@K=1.000, nDCG@K=1.000, HitRate@K=1.000.

## Excluded questions

| ID | Reason |
| --- | --- |
| Q013 | expected_route is not PAPER or BOTH |
| Q014 | expected_route is not PAPER or BOTH |
| Q015 | expected_route is not PAPER or BOTH |
| Q016 | expected_route is not PAPER or BOTH |
| Q017 | answerable is false |
| Q018 | expected_route is not PAPER or BOTH |
| Q019 | answerable is false |
| Q020 | expected_route is not PAPER or BOTH |
| Q031 | expected_route is not PAPER or BOTH |
| Q032 | expected_route is not PAPER or BOTH |
| Q033 | expected_route is not PAPER or BOTH |
| Q034 | expected_route is not PAPER or BOTH |
| Q047 | expected_route is not PAPER or BOTH |
| Q048 | expected_route is not PAPER or BOTH |
| Q049 | answerable is false |
| Q050 | answerable is false |
