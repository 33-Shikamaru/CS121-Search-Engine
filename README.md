# Assignment 3 - Indexer and Search Engine

## Overview
We have implemented a custom Indexer and Search Engine for the course CS 121, during the Spring 2024 quarter.

## Milestone 1 - Inverted Index
Our project implements a basic inverted index which stores all tokens and their counts, from our given dataset.

## Milestone 2 - Search and Retrieval Component
We updated our inverted index to a customizable one for enhanced efficiency when searching a user's query.

## Milestone 3 - Search Engine
We finalized our search engine by reworking our indexing, scoring functionality for ranking pages, integrated the GUI, and support caching to further decrease search times.

## Installation
1. (Optional) Create and activate a conda environment
2. Install dependencies by running `pip install -r requirements.txt`

## Usage
1. Execute the index creation by `python index.py` (cd into flask server and search engine folder)
2. Execute the query program by `python query.py` (cd into flask server and search engine folder)
3. Search documents using the custom GUI (install flask and react dependencies)

## Extra Credit Features
1. Detect and eliminate duplicate pages
2. Enhanced our index with word positions
3. Implemented a local GUI using React and Flask