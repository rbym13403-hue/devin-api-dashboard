# Devin API Dashboard

A modern, single-page HTML dashboard for interacting with the [Devin API](https://docs.devin.ai). Built with pure HTML, CSS, and JavaScript — no frameworks or build tools required.

![Dashboard Preview](https://img.shields.io/badge/Devin-API%20Dashboard-6366f1?style=for-the-badge)

## Features

- **Create Sessions** — Start new Devin sessions with full control over parameters (prompt, title, tags, playbook, snapshot, ACU limits, etc.)
- **Send Messages** — Chat-style interface for sending messages to active sessions
- **Session Details** — View full session info including status, messages, tags, and PR links
- **File Upload** — Drag-and-drop file upload with the attachments API
- **Tag Management** — View, add, and update session tags
- **Keyboard Shortcuts** — `Ctrl+1` through `Ctrl+5` to switch tabs

## Getting Started

1. Open `index.html` in your browser
2. Enter your Devin API key in the header
3. Start creating sessions and managing tasks!

### API Key

You can get your API key from the [Devin Settings](https://app.devin.ai/settings). The key is stored only in your browser session and is never saved to disk.

## Tech Stack

- Pure HTML5 + CSS3 + Vanilla JavaScript
- Google Fonts (Cairo for Arabic text, JetBrains Mono for code)
- No dependencies, no build step
- RTL-first design for Arabic UI

## API Endpoints Used

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/sessions` | POST | Create a new session |
| `/v1/sessions/{id}/message` | POST | Send a message to a session |
| `/v1/sessions/{id}` | GET | Get session details |
| `/v1/attachments` | POST | Upload a file |
| `/v1/sessions/{id}/tags` | PUT | Update session tags |

## Note on CORS

If you encounter CORS issues when calling the API from the browser, you may need to:
- Use a CORS proxy
- Deploy behind a reverse proxy that adds CORS headers
- Use a browser extension for development

## License

MIT
