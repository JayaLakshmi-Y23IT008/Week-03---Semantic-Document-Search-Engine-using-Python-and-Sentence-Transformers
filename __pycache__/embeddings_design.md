# Embedding Models and Vector Database Design

## 1. OpenAI Embedding Workflow – Pseudocode

### Indexing

```text
START

Select embedding model:
    model = "text-embedding-3-small"

FOR each workshop document:
    searchable_text = title + description

    embedding = OpenAI Embeddings API(
        text = searchable_text,
        model = model
    )

    record = {
        id: workshop_id,
        vector: embedding,
        metadata: {
            title: workshop_title,
            category: workshop_category,
            date: workshop_date,
            embedding_model: model
        }
    }

    Store record in vector database

END FOR

END
```

### Querying

```text
START

Receive user query

Read embedding_model from index metadata

Generate query embedding using the same model

Compare query embedding with stored vectors

Rank results by cosine similarity

Return the most relevant workshop records

END
```

## 2. Google Gemini Embedding Workflow – Pseudocode

### Indexing

```text
START

Select embedding model:
    model = "gemini-embedding-001"

FOR each workshop document:
    searchable_text = title + description

    embedding = Gemini Embedding API(
        text = searchable_text,
        model = model
    )

    record = {
        id: workshop_id,
        vector: embedding,
        metadata: {
            title: workshop_title,
            category: workshop_category,
            date: workshop_date,
            embedding_model: model
        }
    }

    Store record in vector database

END FOR

END
```

### Querying

```text
START

Receive user query

Read embedding_model from index metadata

Generate query embedding using the same model

Compare query embedding with stored vectors

Rank results by cosine similarity

Return the most relevant workshop records

END
```

**Important:** The document embeddings and query embeddings must use compatible model configurations and vector dimensions. If the model changes, the index should be rebuilt or migrated appropriately.

## 3. Vector Database Record Design

A workshop record can contain the following fields:

| Field | Storage Type | Reason |
|---|---|---|
| id | Metadata | Unique document identification |
| title | Metadata and searchable content | Identification and retrieval |
| category | Metadata | Category filtering |
| date | Metadata | Date filtering |
| description | Searchable vector content | Semantic meaning |
| embedding_model | Metadata | Records which model generated the vector |
| embedding | Vector field | Semantic similarity search |

### Metadata vs Searchable Vector Content

**Metadata:** Stores structured information such as ID, title, category, date, and embedding model. It supports filtering, identification, and record management.

**Searchable Vector Content:** Stores the semantic representation of the workshop description and title. It supports similarity-based retrieval.

The title is included in the text used to generate embeddings, while also being retained as metadata for display and filtering.

## 4. Key Observation

Recording the embedding model in index metadata helps identify which model generated each vector. Using a compatible model for query embedding ensures meaningful similarity comparisons and reliable semantic retrieval.