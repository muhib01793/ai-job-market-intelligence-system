
import { defineConfig, devices } from "@playwright/test";
import path from "node:path";
import { fileURLToPath } from "node:url";

const frontendDir = path.dirname(fileURLToPath(import.meta.url));
const projectRoot = path.resolve(frontendDir, "..");
const backendDir = path.join(projectRoot, "backend");

const pythonExe = path.join(
  backendDir,
  "venv",
  "Scripts",
  "python.exe"
);

export default defineConfig({
  testDir: "./tests/e2e",

  fullyParallel: false,

  reporter: "list",

  timeout: 60000,

  expect: {
    timeout: 15000
  },

  use: {
    baseURL: "http://127.0.0.1:5173",
    trace: "retain-on-failure"
  },

  projects: [
    {
      name: "chromium",
      use: {
        ...devices["Desktop Chrome"]
      }
    }
  ],

  // Automatically start backend and frontend before testing
  webServer: [
    {
      command: `"${pythonExe}" -m uvicorn app.main:app --host 127.0.0.1 --port 8000`,
      cwd: backendDir,
      url: "http://127.0.0.1:8000/api/health",
      reuseExistingServer: !process.env.CI,
      timeout: 120000
    },
    {
      command: "npm run dev -- --host 127.0.0.1",
      cwd: frontendDir,
      url: "http://127.0.0.1:5173",
      reuseExistingServer: !process.env.CI,
      timeout: 120000
    }
  ]
});
