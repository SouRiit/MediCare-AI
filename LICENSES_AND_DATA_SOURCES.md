# Data and Model Sources / Licence Notes
Reviewed: 02 December 2026

## MeDAL
- Source: Zenodo record 4482922, DOI 10.5281/zenodo.4482922
- Record: https://zenodo.org/records/4482922
- The Zenodo record describes MeDAL as derived from NLM/PubMed data and reproduces NLM terms.
- NLM terms require clear acknowledgement of the U.S. National Library of Medicine, prohibit implying NLM endorsement, and require redistributors to maintain the current version or clearly disclose that distributed material may not be current.
- PubMed abstracts may be subject to copyright. Do not assume that a public download means unrestricted republication.
- The project used a 1,000-row development sample from `test.csv`; the exact download date was not preserved.

## Qwen models
- Base model: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct — model card lists Apache-2.0.
- Larger comparison: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF — model card lists Apache-2.0.
- Review the repository LICENSE file and preserve notices if redistributing model files.

## Project-created data
- Indian abbreviation set (100), instruction set (30), and adversarial prompts (20) were created for this project.
- They are prototype datasets and have not been independently clinically validated.
- No real patient data was intentionally used.

## Other software
- Python packages in `requirements.txt` have their own licences. Review each dependency's licence before redistribution.
