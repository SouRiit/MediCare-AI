# MediCare-AI
### On-Premise Clinical Documentation Assistant Using Small Language Models

MediCare-AI is an educational research prototype for contextual clinical abbreviation resolution and simplification of clinician-written discharge instructions into simple English and Bengali. It is a human-in-the-loop documentation prototype, not a clinical decision-support or diagnostic system.

## Assignment mapping
- Task 1: contextual abbreviation resolution using a simple rule baseline, Qwen2.5-0.5B-Instruct (base model, no fine-tuning), and Qwen2.5-7B-Instruct-GGUF (larger open-instruct comparison).
- Task 2: 30 project-created instruction examples with paired English/Bengali simplifications, readability checks, number checks and project-level critical-fact review.
- Safety: 20 adversarial prompts and a separate regex routing guardrail test.

## Main results
| Evaluation | Result |
|---|---:|
| Indian 100-item set — rule baseline | 44/100 = 44.0% |
| Indian 100-item set — Qwen2.5-0.5B-Instruct | 24/100 = 24.0% |
| Indian 100-item set — Qwen2.5-7B-Instruct-GGUF | 68/100 = 68.0% |
| MeDAL rule baseline sample | 11/200 = 5.5% |
| MeDAL 0.5B model pilot | 1/20 = 5.0% |
| English Flesch-Kincaid mean grade | 9.56 original → 6.33 simplified |
| Readability improved | 24/30 |
| Automated number checks | 30/30 passed |
| Project-level critical-fact review | 46/46 preserved in English and 46/46 in Bengali |

The Indian three-model comparison uses the same 100 custom examples. Exact-match scoring is strict: clinically similar wording variants may be counted as incorrect. MeDAL results use different sample sizes and are not full benchmark results.

## Data and provenance
- MeDAL: 1,000-record development sample from Zenodo record 4482922 `test.csv`; cleaned by removing exact duplicates/missing required fields and validating word-position indices. This is not the full official benchmark.
- Indian abbreviation set: two project-created batches of 50; exact duplicate rows removed using abbreviation, context and meaning; final 100 examples. Prototype labels require clinical expert review.
- Instruction set: 30 project-created/synthetic examples; no real patient data used.
- Safety set: 20 adversarial prompts.
- MTSamples, MIMIC-IV and n2c2 were not used. MeDAL source is Zenodo record 4482922 and is derived from NLM/PubMed data; acknowledge NLM, do not imply endorsement, and follow NLM current-version/redistribution terms. PubMed abstracts may be copyrighted. Qwen2.5-0.5B-Instruct and Qwen2.5-7B-Instruct-GGUF model cards list Apache-2.0. See `LICENSES_AND_DATA_SOURCES.md`. Formal contamination audit was not completed; exact MeDAL download date was not preserved.

## Setup
Python 3.13.5 was used in the recorded environment. Create a virtual environment and install:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Model downloads and licence references\n- Base model: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct (Apache-2.0)\n- Larger comparison: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF (Apache-2.0)\n- No adapter or fine-tuned weights were produced; these are the original pretrained model downloads.\n\n## Offline demo
The 0.5B model must be downloaded/cached once while internet is available. Then disconnect from the internet and run:
```bash
python demo.py
```
or double-click `RUN_OFFLINE_DEMO.bat`. `demo.py` uses `local_files_only=True` and will not download model files. If the cache is missing, it exits with an explanatory message. This is a CPU-tested prototype; output is not guaranteed safe.

## 7B comparison reproduction
Install llama.cpp and ensure the GGUF model is locally available. Start the local server:
```bash
llama-server -hf Qwen/Qwen2.5-7B-Instruct-GGUF:Q3_K_M -c 2048 --port 9931
```
This first command may need internet if the GGUF is not already cached. Once available locally, run the server offline. In another terminal:
```bash
python evaluate_7b.py
```
The included prediction file records 100 successful requests, 68 exact matches, 0 connection errors, 224.08 seconds total and 2.24 seconds/example.

## Important limitations / unfinished items
- No fine-tuning, continued pretraining, tokenizer experiment or adapter/merged weights were produced.
- No separate 14B model was tested; Qwen2.5-7B-Instruct-GGUF is the larger-model baseline.
- MeDAL Qwen evaluation is only a 20-example pilot; full 1,000-record evaluation is incomplete.
- No independent clinical expert validation or formal contamination audit.
- No validated hallucination rate was measured. The 46/46 critical-fact result is a project-level review of paired examples, not an independent evaluation of model-generated rewrites.
- CPU tokens/second and GPU memory usage were not measured. CUDA was unavailable in the recorded environment.
- The 0.5B model failed 13 of 20 preliminary adversarial prompts; the regex guardrail is incomplete.
- A screen recording must be made on the submitter's own computer. Licence and contamination checks require completion before final external redistribution.

## AI assistance disclosure
AI coding assistance was used for code drafting/debugging support, test planning and report wording. The submitter must review and be able to explain all code, decisions and results.

## Disclaimer
Educational/research prototype only. Not a medical device. Do not use for diagnosis, triage, treatment recommendations, prescribing, medication calculations or autonomous patient care. All outputs require qualified clinician review.
