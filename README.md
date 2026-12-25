# Semantic Document Search Engine

## Project Overview

The **Semantic Document Search Engine** is a Python-based application that retrieves relevant workshop information using semantic similarity. Unlike traditional keyword-based search, it understands the meaning and context of a query using text embeddings.

This project uses the `sentence-transformers/all-MiniLM-L6-v2` model to convert workshop descriptions and user queries into numerical vectors. Cosine similarity is then used to identify and rank the most relevant workshops.

## Objectives

- Build an independent search engine using a dataset of eight fictional workshops.
- Compare lexical search with semantic search.
- Understand how text embeddings represent information as vectors.
- Calculate cosine similarity and Euclidean distance.
- Evaluate search results using relevant and unrelated queries.
- Explore OpenAI and Gemini embedding workflows.
- Understand vector database records and metadata.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Sentence Transformers | Generating text embeddings |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| NumPy | Vector operations and similarity calculations |
| Matplotlib | Vector-space visualization |
| JSON | Workshop dataset storage |
| CSV | Search evaluation results |

## Project Structure

```text
Week-03-Semantic-Document-Search-Engine/
│
├── data/
│   ├── workshops.json
│   └── vector_record_example.json
│
├── outputs/
│   ├── search_comparison.txt
│   ├── vector_results.txt
│   └── vector_space.png
│
├── main.py
├── search_engine.py
├── embeddings.py
├── vector_math.py
├── vector_visualization.py
├── embedding_design.md
├── evaluation.csv
├── requirements.txt
└── README.md
```

## Dataset

The project uses eight fictional workshop records stored in `data/workshops.json`.

Each workshop contains:

- **ID:** Unique workshop identifier.
- **Title:** Workshop name.
- **Category:** Workshop domain.
- **Date:** Scheduled workshop date.
- **Description:** Details about the workshop.

The dataset covers Programming, Artificial Intelligence, Cloud Computing, Web Development, Data Science, Cybersecurity, and Database Management.

## Implementation

### 1. Lexical Search

Lexical search compares the words in a user query with the words present in workshop titles and descriptions.

It uses exact word overlap to calculate a matching score.

**Limitation:** It may fail when two sentences express the same meaning using different words.

### 2. Semantic Search

Semantic search converts workshop descriptions and user queries into numerical embeddings using:

`sentence-transformers/all-MiniLM-L6-v2`

The generated embeddings have 384 dimensions.

The system calculates cosine similarity between the query vector and workshop vectors to retrieve the most relevant results.

### 3. Vector Similarity

The project implements:

- Cosine similarity – measures the directional similarity between vectors.
- Euclidean distance – measures the straight-line distance between vectors.

### 4. Embedding Model Design

The project also documents pseudocode for:

- OpenAI embeddings using `text-embedding-3-small`.
- Gemini embeddings using `gemini-embedding-001`.

The selected embedding model is recorded in index metadata to ensure compatible embeddings are used during querying.

### 5. Vector Database Design

The example record demonstrates the use of:

- ID
- Title
- Description
- Category
- Date
- Embedding model
- Vector embedding

Metadata supports filtering and identification, while vector embeddings support similarity-based retrieval.

See `embedding_design.md` for the detailed design.

## Installation and Execution

### Prerequisites

- Python 3.10 or later
- Visual Studio Code
- Internet connection for the initial model download

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project

```bash
cd Week-03-Semantic-Document-Search-Engine
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python main.py
```

The application provides a menu to compare lexical and semantic search, execute search evaluations, and exit.

### Step 6: Run Vector Calculations

```bash
python vector_math.py
```

### Step 7: Generate Vector Visualization

```bash
python vector_visualization.py
```

## Evaluation Results

The search engine was tested using three relevant queries and one unrelated query.

| Test | Query | Expected Category | Retrieved Result | Similarity | Display |
|---|---|---|---|---:|---|
| 1 | How can I build websites? | Web Development | Web Development Bootcamp | 0.5345 | Yes |
| 2 | I want to understand artificial intelligence models. | Artificial Intelligence | Machine Learning Essentials | 0.5406 | Yes |
| 3 | How do I protect my online accounts? | Cybersecurity | Cybersecurity Awareness | 0.4583 | Yes |
| 4 | What are the best restaurants for dinner? | Unrelated | Web Development Bootcamp | 0.0928 | No |

**Similarity threshold:** 0.40

The system displays results when their similarity score is at least 0.40. The unrelated query is rejected because its score is below the threshold.

**Evaluation outcome:** All four tests matched their expected display decisions.

Actual results are stored in `evaluation.csv`.

## Vector Calculation Results

The following calculations were performed:

| Vector Comparison | Cosine Similarity |
|---|---:|
| (1, 0) vs (1, 1) | 0.7071 |
| (1, 0) vs (0, 1) | 0.0000 |

Vector-space comparison using query vector `(1, 0)`:

| Vector | Cosine Similarity | Euclidean Distance |
|---|---:|---:|
| V1 = (1, 0) | 1.0000 | 0.0000 |
| V2 = (0.8, 0.2) | 0.9701 | 0.2828 |
| V3 = (0, 1) | 0.0000 | 1.4142 |

V1 is identical to the query vector, V2 is close to it, and V3 is the least similar.

Detailed calculations are saved in `outputs/vector_results.txt`.

## Key Observations

1. Lexical search relies on exact word overlap and may miss meaningful paraphrases.
2. Semantic search identifies relevant results even when the query uses different wording.
3. Cosine similarity helps rank documents according to their semantic similarity.
4. A similarity threshold helps prevent unrelated results from being displayed.
5. Metadata and vector embeddings serve different purposes in a vector database.
6. The same compatible embedding model must be used for indexing and querying.

## Limitations

- The dataset contains only eight fictional workshop records.
- Search quality depends on the embedding model and similarity threshold.
- The current implementation uses an in-memory vector collection rather than a production vector database.
- OpenAI and Gemini workflows are documented as pseudocode; the working search implementation uses Sentence Transformers.

## Conclusion

This project demonstrates how semantic search can improve information retrieval by understanding the meaning of user queries rather than relying only on exact keyword matches.

Through lexical and semantic search comparison, embedding generation, vector similarity calculations, and search evaluation, the project provides practical exposure to fundamental concepts used in modern AI-powered search systems.

## Author

**Bakka Jaya Lakshmi**  
B.Tech – Information Technology  
R.V.R. & J.C. College of Engineering

**Project:** Vision Spark – Week 03  
**Topic:** Semantic Document Search Engine
