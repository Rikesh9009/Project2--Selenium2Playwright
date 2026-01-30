# Findings

## Research & Discoveries
- **Protocol:** B.L.A.S.T. (Blueprint, Link, Architect, Stylize, Trigger)
- **Architecture:** A.N.T. 3-layer architecture
- **Command Mapping:**
    - Selenium `findElement` -> Playwright `page.locator`.
    - TestNG `@Test` -> Playwright `test('content', async ({ page }) => { ... })`.
    - Selenium `sendKeys` -> Playwright `locator.fill`.
- **Readability:** Conversion must map Java classes to TypeScript classes/interfaces and maintain directory structures for high readability.
- **Dependencies:** ZIP delivery requires packages like `adm-zip` (Node.js).

## Constraints
- Target Language: TypeScript/JavaScript.
- Target Tool: Playwright.
- Source Tool: Selenium Java + TestNG.
- **Environment:** Node.js/npm missing. Python 3.13 available.
- **Hardware Constraints:** Disk space high (codellama pull failed), Memory tight (2.3GB limit).
- **Pivot:** Using Python for backend, Vanilla HTML/CSS/JS for UI, and **llama3.2:latest** as the optimized LLM.

## Infrastructure
- OS: Windows.
- Workspace: `c:\Users\tirum\OneDrive\Documents\AI Tester BluePrint\Project2- Selenium2PlaywrightLocalLLM`.
