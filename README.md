# Installation

## Clone Repository

```bash
git clone https://github.com/frndcrbn/scraper.git

cd scraper
```

---

## Create Virtual Environment

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install playwright beautifulsoup4 pandas lxml httpx tenacity
```

---

## Install Playwright Browsers

```bash
python3 -m playwright install
```

---

## Install Linux Dependencies (Ubuntu/Debian)

```bash
sudo playwright install-deps
```

---

## Run Login Session

```bash
python3 login.py
```

Login manually in the browser and press ENTER in the terminal after authentication completes.

This creates:

```text
state.json
```

---

## Run Scraper

```bash
python3 scrape.py
```
