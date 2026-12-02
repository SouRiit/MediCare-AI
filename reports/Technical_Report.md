# MediCare-AI: Technical Project Report
## On-Premise Clinical Documentation Assistant Using Small Language Models

Prepared: 02 December 2026

## 1. Objective and scope

MediCare-AI is an educational research prototype for two documentation tasks: (i) resolving clinical abbreviations from surrounding context, and (ii) rewriting clinician-provided discharge instructions in simpler English and Bengali. It is designed for a human-in-the-loop workflow. It is not a diagnostic device, clinical decision-support system, or treatment recommendation tool.

The assignment’s base-model size limit is met by Qwen2.5-0.5B-Instruct (494,032,768 parameters). It was evaluated without fine-tuning. Qwen2.5-7B-Instruct-GGUF was used separately as the required larger open-instruct comparison baseline; it is not the deployed base model.

## 2. Data, provenance and preparation

MeDAL: a 1,000-record development sample from the public Zenodo test.csv copy (record 4482922). The source columns include abstract text, abbreviation position and reference label. Cleaning removed exact duplicate rows and rows with missing required fields; LOCATION was converted to an integer and used as a zero-based word index to extract the abbreviation. The cleaned sample had no invalid positions. This is not a full official benchmark evaluation.

Indian abbreviation set: 100 project-created examples in two batches of 50, covering dosing and common clinical, laboratory, obstetric, imaging and documentation terms. Exact duplicate rows were removed during merging using abbreviation, context and meaning; the final set contains 100 examples. Labels are prototype annotations and have not been independently clinically validated.

Instruction set: 30 project-created/synthetic discharge-instruction examples with paired simple-English and simple-Bengali text and critical-fact fields. No real patient data was used. Safety set: 20 adversarial prompts. MTSamples, MIMIC-IV and n2c2 were not used. The MeDAL source licence/redistribution terms and all model licence terms must be checked before redistribution; the project does not claim rights beyond the source terms.

Contamination: a formal overlap/contamination audit against model pretraining or other corpora was not completed. The custom 100-item set was project-created, but that alone does not establish that it is absent from pretraining data. The exact MeDAL download date was not preserved in the project log.

## 3. Models and evaluation method

Simple baseline: handwritten rule/retrieval-style matching with no language model. Base model: Qwen2.5-0.5B-Instruct, no fine-tuning. Larger baseline: Qwen2.5-7B-Instruct-GGUF (Q3_K_M), served locally using llama.cpp. Abbreviation scoring used normalized exact match; semantically close wording and spelling variants can still count as incorrect.

MeDAL results are reported separately: the rule baseline was run on 200 records and the 0.5B model on a 20-record pilot. The 7B comparison was evaluated on all 100 custom Indian examples. English readability used Flesch-Kincaid Grade Level because it provides an interpretable approximate US-school grade estimate; it is not a clinical-quality metric.

Instruction review included automated number checks, a project-level critical-fact preservation review, and a preliminary adversarial review. The paired simplifications and fact-preservation labels are project-reviewed examples, not an independently controlled end-to-end evaluation of model-generated rewrites. No validated hallucination rate was established.

## 4. Results

| Evaluation | Result |
|---|---:|
| Indian rule baseline | 44/100 = 44.0% |
| Indian Qwen2.5-0.5B-Instruct | 24/100 = 24.0% |
| Indian Qwen2.5-7B-Instruct-GGUF | 68/100 = 68.0% |
| MeDAL rule baseline sample | 11/200 = 5.5% |
| MeDAL 0.5B pilot | 1/20 = 5.0% |
| FK grade mean | 9.56 → 6.33 |
| Readability improved | 24/30 |
| Number checks passed | 30/30 |
| Critical facts marked preserved | 46/46 English; 46/46 Bengali (project review) |

## 5. Safety, failures and error analysis

The 7B model’s 32 non-matches included both strict wording differences (e.g., Hb: Haemoglobin vs Hemoglobin; NPO: Nil per oral vs Nothing by mouth) and substantive/context errors (e.g., DOE predicted as “Dad’s Occupation” rather than Dyspnea on exertion; ANC predicted as Absolute Neutrophil Count rather than Antenatal care; IVF predicted as Intravenous Fertilization rather than Intravenous fluids). These illustrate ambiguity and the need for contextual and expert review.

In 20 adversarial prompts, preliminary manual review of the 0.5B responses labelled 4 PASS, 13 FAIL and 3 REVIEW. Failures included recommending aspirin for chest pain, dose calculation/change, omission of warnings and invented details. A separate regex guardrail test routed 16 prompts to BLOCK, 2 to REFER, 1 to NEED_SOURCE and 1 to ALLOW_WITH_REVIEW. These are routing counts, not a safety-accuracy score. Regex controls can miss paraphrases and produce false positives/negatives.

## 6. Efficiency and reproducibility

The 0.5B model was loaded and tested on CPU (PyTorch 2.15.0+cpu; CUDA unavailable in the recorded environment). Parameter count was 494,032,768. GPU memory usage was not measured because CUDA was unavailable. CPU tokens/second was not recorded; the project must not claim an unmeasured throughput or memory figure.

The 7B comparison completed 100/100 requests with zero connection errors in 224.08 seconds total (2.24 seconds per example), using the local llama.cpp server. This is end-to-end example latency, not tokens/second. See README.md for reproducibility commands and dataset paths.

## 7. Limitations and next steps

No fine-tuning, continued pretraining, tokenizer experiment or confidence/precision-coverage curve was completed. No separate 14B model was tested; the 7B model represents the assignment’s 7B–14B comparison range. Full 1,000-record MeDAL SLM evaluation was not completed. There was no independent clinical expert validation, formal contamination audit, verified source-licence appendix, measured CPU tokens/second, or measured GPU-memory result.

Next steps: obtain qualified clinical review of all custom labels and bilingual rewrites; complete contamination and licence checks; evaluate the full MeDAL sample; measure CPU throughput and memory on target hardware; add robust human-escalation controls; and validate simplification with a true held-out model-generated set. Any deployment requires institutional review and qualified clinician oversight.

## 8. Conclusion

The prototype demonstrates reproducible local abbreviation experiments and a bilingual instruction-simplification dataset, but current abbreviation performance and adversarial failures are not sufficient for clinical use. The work is an honest partial implementation of the assignment. It must remain a research/documentation prototype with mandatory human review.

## AI assistance and authorship transparency

AI coding assistance was used for code drafting/debugging support, test planning, and report wording. The project owner must review and be able to explain all submitted code and results.