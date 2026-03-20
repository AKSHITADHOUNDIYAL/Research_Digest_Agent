## How the Agent Processes Sources (Step-by-Step)

1. Content Ingestion  
   - Reads URLs from `data/sample_urls.txt`  
   - Fetches web pages using HTTP requests  
   - Parses HTML using BeautifulSoup  
   - Extracts and cleans readable text  
   - Stores metadata such as source URL and content length  

2. Claim Extraction  
   - Splits cleaned text into sentences  
   - Filters meaningful sentences based on length and readability  
   - Treats selected sentences as claims  
   - Each claim is stored along with its source  

3. Deduplication & Grouping  
   - Converts each claim into embeddings using Sentence Transformers (`all-MiniLM-L6-v2`)  
   - Computes similarity using cosine similarity  
   - Groups claims with similarity above a threshold (default = 0.7)  
   - Each group represents a theme  
   - Assigns a confidence score based on similarity  

4. Digest Generation  
   - Groups are converted into structured themes  
   - Outputs generated:
     - `digest.md` → human-readable summary  
     - `sources.json` → structured claim and source mapping  

---

## How Claims Are Grounded

All claims are directly extracted from the source text.  
Each claim is a sentence taken from the original document and is stored with its corresponding source URL.  
The system does not generate or hallucinate new information.

---

## How Deduplication / Grouping Works

- Each claim is converted into a vector embedding  
- Cosine similarity is calculated between claims  
- If similarity exceeds a defined threshold, claims are grouped together  
- Each group represents semantically similar ideas  
- A confidence score is assigned based on similarity value  

---

## Limitation

The system uses rule based sentence extraction, which may include noisy or irrelevant sentences, especially from complex or unstructured web pages.

---

## Improvement (Future Work)

Integrating a language model (LLM) for intelligent claim extraction and summarization would improve accuracy, reduce noise, and generate higher-quality insights.
