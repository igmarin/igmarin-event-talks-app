# BigQuery Release Notes Viewer

A lightweight web application that fetches and displays the latest [BigQuery Release Notes](https://docs.cloud.google.com/feeds/bigquery-release-notes.xml) using Python Flask and vanilla HTML/CSS/JS.

## Features
- **Live Feed Parsing**: Automatically fetches the official Atom feed and presents it in a clean, readable format.
- **Refresh Capability**: Refresh the feed anytime without a full page reload.
- **Twitter Integration**: Share specific release updates easily via pre-populated tweets.

## Tech Stack
- **Backend**: Python 3, Flask, `requests`
- **Frontend**: Vanilla HTML5, CSS3, JavaScript (Fetch API)

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/igmarin/igmarin-event-talks-app.git
   cd igmarin-event-talks-app
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser and navigate to `http://127.0.0.1:5000`
