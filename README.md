# URLPulse

A lightweight Python-based URL health checker that monitors HTTP
status codes and measures website response times.

## Features

- HTTP status code monitoring
- Response time measurement in milliseconds
- Configurable request timeout
- JSON-based URL configuration
- Reusable timing decorator

## Tech Stack

- Python
- Requests
- JSON
- functools
- time

## Installation

Clone the repository:

```bash
git clone https://github.com/Suryanshuv14/URLPulse.git
cd URLPulse
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Add URLs to `urls.json`:

```json
{
    "urls": [
        "https://google.com",
        "https://github.com"
    ]
}
```

## Usage

```bash
python main.py
```

## Project Structure

```text
URLPulse/
├── main.py
├── urls.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Roadmap

- [x] HTTP status code checking
- [x] Response time measurement
- [x] JSON-based URL loading
- [ ] Automated multiple URL checking
- [ ] Exception handling
- [ ] Concurrent requests
- [ ] Logging and report generation
- [ ] Periodic health monitoring

## Project Status

Currently under development.