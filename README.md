
<div align="center">

# Help Centre Answer Bot

### AI-Powered Customer Support Knowledge Retrieval System

An intelligent help-centre answer bot built for **Hearth Fibre**, a home broadband provider in India. The system processes customer questions, retrieves relevant information from 40 help-centre articles, and generates concise, evidence-based answers with source citations.

It uses **TF-IDF vectorization and cosine similarity** to identify relevant articles, along with safety checks to avoid unsupported answers and prevent instruction manipulation.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-Machine_Learning-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Numerical_Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![NLP](https://img.shields.io/badge/NLP-Text_Retrieval-6C5CE7?style=for-the-badge)](https://scikit-learn.org/)

---

**Find relevant answers. Cite the source. Never guess.**

</div>

---

## The Problem

Customers often struggle to find answers in lengthy help-centre documentation. They prefer asking questions directly rather than manually searching through multiple support articles.

Traditional keyword-based search may retrieve irrelevant information, miss related articles, or fail to recognize when the available documentation does not contain an answer.

For a broadband provider, giving incorrect information about pricing, plans, refunds, upgrades, or service policies can negatively impact customer trust.

## The Solution

**Help Centre Answer Bot** automates customer question answering using a lightweight information retrieval pipeline.

The system searches through 40 Markdown help-centre articles and processes 60 real customer questions. It identifies relevant articles using TF-IDF vectorization and cosine similarity, extracts relevant sentences, and generates concise responses based on the retrieved content.

The system also includes safety checks to detect prompt injection attempts, assess article relevance, and flag potentially outdated documentation.

Its primary objective is to provide reliable answers with article references and abstain when sufficient supporting information is unavailable.

## Features

| Features | Description |
|---|---|
| Article Processing | Load and extract information from 40 Markdown help-centre articles. |
| Customer Question Processing | Read and process customer questions from CSV files. |
| TF-IDF Vectorization | Convert article content and customer questions into numerical representations. |
| Cosine Similarity | Calculate similarity between customer questions and available articles. |
| Top-K Retrieval | Retrieve up to three relevant articles for each customer question. |
| Sentence Extraction | Identify relevant sentences from retrieved articles. |
| Evidence-Based Answers | Generate responses using extracted article content rather than inventing information. |
| Prompt Injection Detection | Detect common attempts to override the bot's instructions. |
| Relevance Checking | Apply a similarity threshold to filter potentially irrelevant articles. |
| Article Freshness Checking | Identify articles that may require review because of their update dates. |
| Source Citations | Include the article IDs used to generate each answer. |
| Safe Abstention | Return an appropriate response when sufficient information is unavailable. |
| CSV Export | Generate a structured `answers.csv` file containing all processed questions and answers. |
| Processing Summary | Report total questions answered and questions that could not be answered. |

## Architecture

<div align="center">

<img src="Help Centre Answer Bot Architecture.png" alt="Help Centre Answer Bot System Architecture" width="100%"/>

</div>

### Processing Pipeline

1. **Input** — Load 40 Markdown help-centre articles and 60 customer questions from `questions.csv`.
2. **Data Loading** — Extract article IDs, titles, last updated dates, and article content.
3. **Vectorization** — Convert article text into numerical representations using TF-IDF.
4. **Article Retrieval** — Calculate cosine similarity and retrieve up to three relevant articles for each question.
5. **Guardrails** — Check prompt injection patterns, retrieval relevance, and article freshness.
6. **Answer Generation** — Extract relevant sentences from retrieved articles and construct concise responses.
7. **Source Attribution** — Collect the article IDs used to generate each response.
8. **Batch Processing** — Process all 60 customer questions and track answered and unanswered counts.
9. **Output Generation** — Export the results into `answers.csv` with the required columns.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas |
| Numerical Computing | NumPy |
| Text Vectorization | Scikit-learn TF-IDF Vectorizer |
| Similarity Search | Cosine Similarity |
| Natural Language Processing | Text preprocessing, sentence extraction, regular expressions |
| Retrieval Method | Top-K Article Retrieval |
| Safety Checks | Rule-Based Guardrails |
| Input Format | Markdown, CSV |
| Output Format | CSV |

## System Workflow

The system follows a retrieval-based architecture:

**1. Data Loading**

- Read all 40 Markdown articles.
- Extract article metadata and content.
- Load customer questions from `questions.csv`.

**2. Article Vectorization**

- Combine article titles and content.
- Apply TF-IDF vectorization.
- Build a searchable numerical representation of the articles.

**3. Similarity-Based Retrieval**

- Convert each customer question into a TF-IDF vector.
- Calculate cosine similarity against article vectors.
- Rank articles based on their similarity scores.
- Retrieve the top three relevant articles.

**4. Guardrails and Validation**

- Detect common prompt injection patterns.
- Check retrieval relevance.
- Identify potentially outdated articles.
- Avoid generating answers when no relevant information is retrieved.

**5. Answer Generation**

- Extract sentences from retrieved articles.
- Calculate sentence-level similarity with the customer question.
- Select the most relevant sentences.
- Generate an extractive response using the original article content.
- Collect corresponding article IDs.

**6. Output Generation**

- Process all customer questions.
- Generate answers and source references.
- Save the final results in `answers.csv`.
- Display the final processing summary.

## Project Structure

```text
Help-Centre-Answer-Bot/
│
├── articles/
│   ├── A01.md
│   ├── A02.md
│   ├── A03.md
│   ├── ...
│   └── A40.md
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py          # Load articles and customer questions
│   ├── retriever.py             # TF-IDF and cosine similarity retrieval
│   ├── guardrails.py            # Safety and validation checks
│   └── answer_generator.py      # Evidence-based answer generation
│
├── questions.csv                # Input customer questions
├── answers.csv                  # Generated answers and article citations
│
├── main.py                      # Main application and batch processing
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
└── Help Centre Answer Bot Architecture.png
                                  # System architecture diagram
```

## Input and Output

### Input

The project accepts two input sources:

**1. Help Centre Articles**

The `articles/` directory contains 40 Markdown files, from `A01.md` to `A40.md`.

Each article contains:

- Article title
- Article ID
- Last updated date
- Article content

**2. Customer Questions**

The `questions.csv` file contains 60 customer questions.

Expected format:

```csv
id,question
Q01,Customer question 1
Q02,Customer question 2
Q03,Customer question 3
```

### Output

The system generates a file named `answers.csv`.

It contains exactly three columns:

| Column | Description |
|---|---|
| id | Original customer question ID |
| answer | Generated answer or safe abstention response |
| article_ids | Semicolon-separated IDs of supporting articles |

Example:

```csv
id,answer,article_ids
Q01,"Answer based on retrieved article content.",A01
Q02,"I couldn't find sufficient information in our help centre to answer this question accurately.",
Q03,"Answer supported by multiple articles.",A03;A04
```

The example rows are illustrative.

If no article is used, the `article_ids` field is left empty.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Visual Studio Code (recommended)
- pip package manager

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Help-Centre-Answer-Bot
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

Execute the following command from the project root directory:

```bash
python main.py
```

### 5. Generate the output

After successful execution, the system automatically generates:

```text
answers.csv
```

The output file contains answers for all 60 customer questions, together with their supporting article references.

## Execution Summary

After processing all customer questions, the application displays a summary containing:

```text
=============================================
         HEARTH FIBRE ANSWER BOT
=============================================

Articles loaded: 40
Questions loaded: 60

Processing customer questions...

Q01 - ANSWERED
Q02 - ANSWERED
Q03 - UNANSWERED
...
Q60 - ANSWERED

=============================================
              FINAL REPORT
=============================================

Total Questions : 60
Answered        : XX
Could Not Answer: XX

Output File: answers.csv

=============================================
```

*The actual answered and unanswered counts depend on the retrieved evidence.*

## Scalability and Reliability

For a production environment handling approximately 30,000 customer chats per day, the following improvements can be considered:

- **Scalable Deployment:** Deploy multiple application instances behind a load balancer to distribute incoming requests.
- **Retrieval Optimization:** Precompute and cache article vectors instead of rebuilding the TF-IDF index for every request.
- **Caching:** Cache frequently asked questions and their validated responses.
- **Monitoring:** Track unanswered questions, retrieval scores, incorrect citations, and customer feedback.
- **Quality Evaluation:** Maintain a human-reviewed evaluation dataset to measure answer correctness, citation accuracy, and abstention quality.
- **Safety and Reliability:** Use stronger fact verification, article version management, and human escalation for conflicting or unsupported information.

## Limitations

- TF-IDF primarily relies on lexical similarity and may not recognize semantically related expressions.
- Similarity scores do not guarantee factual correctness.
- Extractive answer generation may not fully understand complex questions or combine information across articles correctly.
- Prompt injection detection currently relies on predefined patterns.
- Article freshness checks identify potentially outdated content but do not independently resolve conflicting policies.

These limitations provide opportunities for future improvements.

## Future Enhancements

- [ ] Replace TF-IDF with semantic embeddings for improved retrieval.
- [ ] Add stronger evidence verification before generating answers.
- [ ] Implement article version management and conflict resolution.
- [ ] Integrate an LLM for more natural responses with strict source grounding.
- [ ] Add human escalation for unresolved customer questions.
- [ ] Develop a web-based customer support chat interface.
- [ ] Add retrieval evaluation and automated quality monitoring.

## Developer

## Connect with the Project Maintainer

[![Email](https://img.shields.io/badge/Email-Contact_Me-D14836?logo=gmail&logoColor=white)](mailto:diyapandya1012@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Diya_Pandya-0A66C2?logo=linkedin)](https://www.linkedin.com/in/diya-pandya-399b382b1/)
[![GitHub](https://img.shields.io/badge/GitHub-diyapandya-181717?logo=github)](https://github.com/diyapandya)

## License

This project is open source and available for educational and learning purposes.

---

<div align="center">

**Help Centre Answer Bot — Find Answers. Cite Sources. Never Guess.**

</div>
