# Books

A collection of books written with [mdBook](https://rust-lang.github.io/mdBook/).

## Books

### [AI Engineering Foundation](ai-engineering-foundation/src/SUMMARY.md)

A Thai-language introduction to AI engineering. The first chapter explains how to call LLMs through an OpenAI-compatible Chat Completions API.

## Preview a book locally

Install [mdBook](https://rust-lang.github.io/mdBook/guide/installation.html), then run this from the repository root:

```bash
mdbook serve ai-engineering-foundation
```

mdBook serves the book locally and rebuilds it as you edit the source. To create a static build instead, run:

```bash
mdbook build ai-engineering-foundation
```

The source files are in `ai-engineering-foundation/src/`; generated output is written to `ai-engineering-foundation/book/`.
