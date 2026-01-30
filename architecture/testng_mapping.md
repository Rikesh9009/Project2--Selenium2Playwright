# SOP: TestNG to Playwright Mapping

## Goal
Map TestNG annotations and assertions to Playwright/Vitest equivalents.

## Mapping Table
| TestNG Annotation | Playwright Equivalent |
|-------------------|-----------------------|
| `@Test`           | `test('name', async ({ page }) => { ... })` |
| `@BeforeMethod`   | `test.beforeEach(async ({ page }) => { ... })` |
| `@AfterMethod`    | `test.afterEach(async ({ page }) => { ... })` |
| `@BeforeClass`    | `test.beforeAll(async () => { ... })` |
| `@DataProvider`   | Array-based loop with `test()` inside |

## Assertions
- `Assert.assertEquals(actual, expected)` -> `expect(actual).toBe(expected)` or `await expect(locator).toHaveText(expected)`.
- `Assert.assertTrue(condition)` -> `expect(condition).toBeTruthy()`.

## Logic
1. Wrap converted logic in a `test` block.
2. Use `async/await` for every interactive command.
3. Import dependencies from `@playwright/test`.
