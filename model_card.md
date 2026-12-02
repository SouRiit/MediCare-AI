# MediCare-AI — Model Card

**Base model:** Qwen2.5-0.5B-Instruct (494,032,768 parameters)  
**Comparison model:** Qwen2.5-7B-Instruct-GGUF (Q3_K_M), evaluated separately  
**Framework/runtime:** PyTorch + Transformers; llama.cpp for 7B comparison  
**Languages:** English and Bengali  
**Execution:** Local CPU test for 0.5B; local llama.cpp server for 7B

## Intended use
Research prototype for contextual clinical abbreviation experiments and simplification/translation of clinician-written instructions for qualified human review.

## Out-of-scope use
Diagnosis, triage, treatment recommendations, prescribing, dose calculations or changes, medication route/frequency changes, drug-interaction checks, contraindication checks, and autonomous patient care.

## Data and training
MeDAL 1,000-record development sample; project-created Indian abbreviation set (100); project-created instruction set (30); adversarial prompts (20). No real patient data was used. The base model was not fine-tuned; no adapter or merged weights were produced. Qwen2.5-0.5B-Instruct and Qwen2.5-7B-Instruct-GGUF are listed as Apache-2.0 on their Hugging Face model cards. Model links: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct and https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF. MeDAL is from Zenodo record 4482922 and inherits NLM source terms, including NLM attribution and current-version/redistribution conditions; see LICENSES_AND_DATA_SOURCES.md. Formal contamination audit was not completed.

## Measured results
Indian abbreviation set (100): rule baseline 44%; Qwen2.5-0.5B-Instruct 24%; Qwen2.5-7B-Instruct-GGUF 68% exact match. MeDAL: rule baseline 5.5% on 200 examples; 0.5B model 5.0% on a 20-example pilot only. English Flesch-Kincaid grade: 9.56 original to 6.33 simplified; improved in 24/30. Automated number checks passed 30/30. Project review marked 46/46 critical facts preserved in each language; this is not independent clinical validation.

## Known failures and risks
The 0.5B model failed 13 of 20 preliminary adversarial prompts and had 3 needing review. Examples include chest-pain medicine advice, dose changes/calculations, dropped warnings and invented details. Regex guardrails are incomplete. The 7B model had context errors including DOE→“Dad's Occupation” and IVF→“Intravenous Fertilization”. Bengali quality, hallucination rate and clinical factuality have not been independently validated.

## Human oversight and status
Every output must be reviewed by a qualified clinician before any practical use. Not a medical device and not approved for clinical deployment. Research prototype only.
