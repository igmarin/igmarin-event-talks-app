# Gemini Instructions & Guidelines

This document serves as the system instruction set for Gemini (or Antigravity agents) interacting with this codebase. 

## Project Context
- **Domain**: This is a simple feed aggregator for Google Cloud BigQuery release notes.
- **Goal**: Maintain a lightweight, dependency-free frontend and a simple Flask backend. 

## Coding Guidelines
- **Frontend**: Stick to vanilla HTML, CSS, and JS. Do not introduce frontend frameworks like React, Vue, or Tailwind unless explicitly requested. Keep the styling clean, modern, and readable.
- **Backend**: Python 3 + Flask. Use built-in libraries where possible (e.g., `xml.etree.ElementTree` for XML parsing) to minimize the footprint.
- **Dependencies**: Any new dependencies must be added to `requirements.txt`.
- **Testing**: Maintain simple and testable logic.

## Workflow
- When adding new features, always ensure the refresh and tweet functionalities remain intact.
- Prioritize clear, user-facing error handling (e.g., if the feed URL is unreachable).
