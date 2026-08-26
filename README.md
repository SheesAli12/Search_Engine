# Search Engine

A custom search engine built from scratch in Python, implementing core data structures and information retrieval techniques used in real-world search systems.

## Overview

This project demonstrates how a search engine indexes, stores, and retrieves documents efficiently using fundamental data structures rather than relying on external search libraries. It was built to explore how indexing, ranking, and retrieval work at a low level.

## Data Structures Implemented

- **AVL Tree** — self-balancing binary search tree used for efficient, ordered indexing
- **Binary Search Tree (BST)** — baseline structure for comparison and sorted retrieval
- **Hash Table** — enables near-constant time lookups for indexed terms
- **Trie** — supports fast prefix-based search and autocomplete-style queries
- **Linked List** — used for chaining and collision handling within the hash table

## How It Works

1. Documents from a Wikipedia dataset are parsed and tokenized
2. Terms are indexed using the data structures above, mapping words to the documents they appear in
3. Queries are processed against the index to retrieve and rank relevant documents
4. Performance and lookup speed can be compared across the different indexing structures

## Tech Stack

- **Language:** Python
- **Dataset:** Wikipedia article dump (used for indexing and query testing)

## Project Structure

```
Search_Engine/
├── AVL.py          # AVL Tree implementation
├── BST.py          # Binary Search Tree implementation
├── HashTable.py     # Hash Table implementation
├── LinkedList.py    # Linked List implementation
├── Trie.py          # Trie implementation
├── Report.docx      # Detailed project report and analysis
└── main.py          # Entry point for running search queries
```

## How to Run

```bash
python main.py
```

## Motivation

This project was built to gain hands-on, practical understanding of the data structures behind real-world search and indexing systems — moving beyond theory into a working implementation that indexes and searches an actual large-scale dataset.

## Author

Syed Shees Ali
