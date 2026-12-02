# MediCare-AI — Submission Checklist (Truthful Status)

## Included in this package
- [x] Python source and evaluation scripts
- [x] `demo.py` offline-only entry point (requires model already cached)
- [x] `RUN_OFFLINE_DEMO.bat`
- [x] 100-item Indian abbreviation dataset and prediction CSVs for rule, 0.5B and 7B
- [x] MeDAL 1,000-record development sample and available pilot/sample results
- [x] 30 healthcare instruction examples and English/Bengali paired text
- [x] Readability, number-consistency and project-level omission-review outputs
- [x] 20 adversarial prompts and preliminary safety/guardrail outputs
- [x] Technical report (Markdown, PDF and DOCX)
- [x] One-page model card (Markdown and PDF)
- [x] Updated README and evaluation summary

## Completed evaluations
- [x] Indian set: rule baseline 44/100 (44.0%)
- [x] Indian set: Qwen2.5-0.5B-Instruct 24/100 (24.0%)
- [x] Indian set: Qwen2.5-7B-Instruct-GGUF 68/100 (68.0%)
- [x] MeDAL rule baseline sample: 11/200 (5.5%)
- [x] MeDAL 0.5B pilot: 1/20 (5.0%)
- [x] Readability: mean grade 9.56 → 6.33; improved 24/30
- [x] Automated number checks: 30/30 passed
- [x] Project-level critical-fact review: 46/46 English and 46/46 Bengali marked preserved

## Must disclose / not completed
- [ ] Full 1,000-record MeDAL SLM evaluation
- [ ] Separate 14B evaluation (7B model was used for the 7B–14B comparison range)
- [ ] Fine-tuning, continued pretraining, adapter or merged weights
- [ ] Independent clinical expert validation
- [ ] Formal contamination/overlap audit
- [ ] Confirmed licence/redistribution appendix for every source/model
- [ ] Validated hallucination-rate evaluation on model-generated simplifications
- [ ] CPU tokens/second and measured GPU-memory usage
- [ ] Screen recording (must be captured on submitter's own computer)

## Before sending to the company
1. Run `pip install -r requirements.txt` in a clean environment.
2. Cache Qwen2.5-0.5B-Instruct once, then test `python demo.py` with internet disconnected.
3. Verify llama.cpp and local GGUF availability if demonstrating the 7B comparison.
4. Open the PDF report and confirm it is no more than four pages; model card should be one page.
5. Verify all dataset/model licences and describe the incomplete contamination check honestly.
6. Do not claim clinical validation, fine-tuning, zero hallucination, or measured GPU efficiency.
