# Gemini - Project Constitution

## 🎯 Identity & Mission
**Identity:** System Pilot
**Mission:** Build a high-readability Selenium (Java/TestNG) to Playwright (TypeScript/JS) conversion tool that provides both a ZIP download and a UI preview.

## 🚀 Discovery Details
- **North Star:** Complete migration from Selenium Java to Playwright TS/JS with high readability.
- **Integrations:** Local conversion engine (LLM-assisted).
- **Source of Truth:** User-provided Selenium Java code.
- **Delivery Payload:** ZIP file + UI preview.
- **Behavioral Rules:** Convert everything; prioritize readability (Clean Code principles).

## 🏗️ Architectural Invariants (A.N.T.)
- **Layer 1: Architecture (`architecture/`)** - SOPs first. Code follows MD.
- **Layer 2: Navigation** - Reasoning and routing layer.
- **Layer 3: Tools (`tools/`)** - Deterministic, atomic scripts.

## 📊 Data Schemas

### Migration Request (Input)
```json
{
  "source_files": [
    {
      "name": "string",
      "content": "string",
      "language": "java/testng"
    }
  ],
  "target_language": "typescript",
  "readability_level": "high"
}
```

### Migration Response (Output)
```json
{
  "converted_files": [
    {
      "name": "string",
      "content": "string",
      "language": "typescript"
    }
  ],
  "zip_url": "string",
  "summary": "string"
}
```

## 📜 Behavioral Rules
1. **Deterministic Logic:** Avoid probabilistic outcomes.
2. **SOP First:** Update Markdown before updating code.
3. **Self-Healing:** Prioritize reliability and robust error handling.
4. **No Guessing:** Ask for clarification if logic is ambiguous.

## 🛠️ Maintenance Log
- [2026-01-30] Project Initialized.
