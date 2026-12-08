
import { test, expect } from "@playwright/test";


test("01 - Overview dashboard loads real KPIs", async ({ page }) => {

  await page.goto("/overview");

  await expect(
    page.getByRole("heading", { name: "Market Overview" })
  ).toBeVisible();

  await expect(
    page.getByText("30,613", { exact: true })
  ).toBeVisible();

});


test("02 - Job Demand supports Pakistan and Global", async ({ page }) => {

  await page.goto("/job-demand");

  await expect(
    page.getByRole("heading", { name: "Job Demand Intelligence" })
  ).toBeVisible();

  await page.getByRole("button", {
    name: "Global",
    exact: true
  }).click();

  await expect(
    page.getByText("Global Job Market", { exact: true })
  ).toBeVisible();

});


test("03 - Salary Intelligence loads salary data", async ({ page }) => {

  await page.goto("/salary");

  await expect(
    page.getByRole("heading", { name: "Salary Intelligence" })
  ).toBeVisible();

  await expect(
    page.getByText("Salary Group Analysis")
  ).toBeVisible();

});


test("04 - Skills Intelligence supports both markets", async ({ page }) => {

  await page.goto("/skills");

  await expect(
    page.getByRole("heading", { name: "Skills Intelligence" })
  ).toBeVisible();

  await page.getByRole("button", {
    name: "Global",
    exact: true
  }).click();

  await expect(
    page.getByText("Global Market", { exact: true })
  ).toBeVisible();

});


test("05 - Market Analytics supports both markets", async ({ page }) => {

  await page.goto("/analytics");

  await expect(
    page.getByRole("heading", { name: "Market Analytics" })
  ).toBeVisible();

  await page.getByRole("button", {
    name: "Global",
    exact: true
  }).click();

  await expect(
    page.getByText("Global Market", { exact: true })
  ).toBeVisible();

});


test("06 - Global and Pakistan ML predictions work", async ({ page }) => {

  await page.goto("/career-insights");

  await expect(
    page.getByRole("heading", {
      name: "Career Insights & ML Intelligence"
    })
  ).toBeVisible();

  // Global prediction
  await page.locator("select").selectOption("global");

  await page.getByPlaceholder("Example: Python Developer")
    .fill("Software Engineer");

  await page.getByRole("button", {
    name: "Generate Prediction"
  }).click();

  await expect(
    page.getByRole("heading", { name: "Prediction Result" })
  ).toBeVisible();

  // Pakistan prediction
  await page.locator("select").selectOption("pakistan");

  await page.getByPlaceholder("Example: Python Developer")
    .fill("Python Developer");

  await page.getByPlaceholder(
    "Enter job requirements, responsibilities and required skills..."
  ).fill(
    "Python developer with experience in FastAPI, Django, SQL and machine learning."
  );

  await page.getByRole("button", {
    name: "Generate Prediction"
  }).click();

  await expect(
    page.getByRole("heading", { name: "Prediction Result" })
  ).toBeVisible();

});
