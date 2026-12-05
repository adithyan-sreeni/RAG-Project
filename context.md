# Context for a LinkedIn post about this RAG project fork

## Project and origin

- This is a small Retrieval-Augmented Generation (RAG) demo: users upload a PDF, retrieve relevant passages, and ask questions answered using a Groq-hosted language model.
- The project was forked from Joanne Koshy (`JoanneKoshy` on GitHub). The original repository is [RAG-Project](https://github.com/JoanneKoshy/RAG-Project).
- The original repository history includes commits dated October 8, 2025. From the perspective of December 2026, that was last year.
- The fork's GitHub description calls it an "Updated version of joanne's basic rag implementation."

## Why the fork was needed

The fork author reports that the original project was difficult to run because of dependency installation failures, Python-version compatibility issues, and LangChain changes. In particular, the required package versions were not specified, making it difficult to reproduce the original environment.

These are the author's experience and motivation; avoid presenting them as independently verified test results.

## What the current fork changes

The current working tree contains changes to the app, utilities, dependencies, and setup documentation:

- Replaces older LangChain imports and APIs with current package-specific integrations: `langchain-core`, `langchain-chroma`, `langchain-groq`, and `langchain-huggingface`.
- Changes PDF processing to produce overlapping word chunks per page and attach source, page, and chunk metadata.
- Uses the `sentence-transformers/all-MiniLM-L6-v2` embedding model and Chroma for vector storage.
- Reads the Groq API key from a local `.env` file rather than embedding it in the application code, and reports a clear message if it is missing when the user asks a question.
- Rewrites the README with Linux and Windows setup instructions, environment variable guidance, usage details, and troubleshooting tips.

## Important accuracy caveats

- The current `requirements.txt` names the required packages but does **not** pin exact versions. Do not claim that dependency versions are now locked or fully reproducible.
- The README says Python 3 but does not state a tested Python version or supported version range. Do not claim Python compatibility has been verified across versions.
- The local edits are currently uncommitted. Describe them as the work being done in the fork, not as a released or merged update.
- Unless separately tested, do not claim that the project works on every platform, that all dependency issues are resolved, or that the app has production-grade reliability.
- Do not include API keys, `.env` contents, or other credentials in the post.

## Suggested post angle

Frame this as a practical learning/building story: a useful RAG demo was hard to reproduce because of version and environment friction, so the fork focuses on modernizing its LangChain integration and making setup clearer. Emphasize the value of reproducible dependencies and useful documentation, while being transparent that exact version pinning and Python-version verification are still follow-up work.

## Repository links

- Fork: https://github.com/adithyan-sreeni/RAG-Project
- Original: https://github.com/JoanneKoshy/RAG-Project
