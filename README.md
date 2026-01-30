# B.L.A.S.T. / SE2PW: Selenium to Playwright Local Converter

B.L.A.S.T. (Blueprint, Link, Architect, Stylize, Trigger) / SE2PW is a high-performance local tool designed to migrate Selenium Java (TestNG) test suites to Playwright TypeScript. 

By leveraging local LLMs (Ollama + TinyLlama/CodeLlama), this tool ensures that your codebase stays local and private while providing high-readability code conversions.

## 🏗 System Architecture

The project follows the **A.N.T. (Architecture, Navigation, Tools)** 3-layer pattern:

```mermaid
graph TD
    UI[Frontend: HTML/CSS/JS] <--> Server[Backend: Python Server]
    Server <--> LLM[Local LLM: Ollama/TinyLlama]
    Server --> Zip[Zip Utility / .tmp Store]
    
    subgraph "A.N.T. Layers"
        Layer1[Architecture: SOPs & Specs]
        Layer2[Navigation: Orchestration Logic]
        Layer3[Tools: Python Execution Scripts]
    end
```

## 🚀 Key Features

- **Local LLM Integration**: Uses Ollama to run models like `tinyllama` or `codellama` locally.
- **Side-by-Side Preview**: Real-time code preview for Selenium-to-Playwright comparison.
- **POM Migration**: Automated mapping for Page Object Model patterns.
- **TestNG to Playwright**: Converts Java annotations (`@Test`, `@BeforeMethod`) to Playwright test structures.
- **Privacy First**: No code leaves your machine.

## 🛠 Tech Stack

- **Frontend**: Vanilla HTML5, CSS3 (Glassmorphism), Modern JavaScript
- **Backend**: Python 3 (HTTP Server)
- **AI Engine**: Ollama (TinyLlama by default for low memory usage)
- **Design**: Plus Jakarta Sans Typography, Dynamic Gradients

## 📋 Quick Start

### 1. Prerequisites
- [Python 3.x](https://www.python.org/)
- [Ollama](https://ollama.com/)

### 2. Pull the LLM
```bash
ollama pull tinyllama
```

### 3. Start the Server
Navigate to the `tools/` directory and run:
```bash
python server.py
```

### 4. Access the UI
Open your browser and navigate to:
[http://localhost:8000](http://localhost:8000)

## 📁 Project Structure

- `web/`: The frontend UI (HTML/CSS).
- `tools/`: Python backend and conversion scripts.
- `architecture/`: Technical specifications for migration logic.
- `findings.md`: Research on Selenium to Playwright mapping.
- `B.L.A.S.T.md`: Project protocol and identity.

---
*Built with ❤️ for the Automation Engineering Community.*
