import { test, expect } from "@playwright/test";

test("home page has Asana-like primary button color", async ({ page }) => {
  await page.goto("http://localhost:3000/");
  const button = page.getByRole("button", { name: "New Project" });
  await expect(button).toHaveCSS("background-color", "rgb(58, 37, 142)");
});

test("home page visual diff with avatar masked", async ({ page }) => {
  await page.goto("http://localhost:3000/");
  const avatar = page.getByLabel("User avatar");
  await expect(page).toHaveScreenshot("home.png", { mask: [avatar] });
});

