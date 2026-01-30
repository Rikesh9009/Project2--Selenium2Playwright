# SOP: POM Migration (Selenium to Playwright)

## Goal
Migrate Selenium Page Object Model (POM) classes to Playwright TypeScript classes with high readability.

## Inputs
- Selenium Java Class (using `@FindBy` or `driver.findElement`)

## Logic
1. **Class Definition:**
   - Selenium: `public class LoginPage { ... }`
   - Playwright: `export class LoginPage { ... }`
2. **Selectors:**
   - Selenium `@FindBy(id = "user") WebElement user;`
   - Playwright: Define readonly locators in constructor.
     ```typescript
     readonly user: Locator;
     constructor(page: Page) {
       this.user = page.locator('#user');
     }
     ```
3. **Methods:**
   - Convert `void login(String u, String p)` to `async login(u: string, p: string)`.
   - Use `await this.user.fill(u)` instead of `user.sendKeys(u)`.

## Edge Cases
- Dynamic locators: Use functions that return locators.
- Iframes: Use `page.frameLocator()`.
