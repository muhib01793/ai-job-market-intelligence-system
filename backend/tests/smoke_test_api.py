
import json
import sys
import urllib.request
import urllib.error


BASE_URL = "http://127.0.0.1:8000"

passed = 0
failed = 0


TEST_CASES = [
    ("Home API", "GET", "/"),
    ("Health Check", "GET", "/api/health"),
    ("Project Information", "GET", "/api/info"),

    ("Overview API", "GET", "/api/overview/"),

    ("Pakistan Job Demand", "GET", "/api/job-demand/?market=pakistan"),
    ("Global Job Demand", "GET", "/api/job-demand/?market=global"),

    ("Salary Intelligence", "GET", "/api/salary/"),

    ("Pakistan Skills", "GET", "/api/skills/?market=pakistan"),
    ("Global Skills", "GET", "/api/skills/?market=global"),

    ("Pakistan Market Analytics", "GET", "/api/market-analytics/?market=pakistan"),
    ("Global Market Analytics", "GET", "/api/market-analytics/?market=global"),

    ("All Model Evaluation", "GET", "/api/evaluation/"),
    ("Pakistan Evaluation", "GET", "/api/evaluation/?market=pakistan"),
    ("Global Evaluation", "GET", "/api/evaluation/?market=global"),

    (
        "Pakistan ML Prediction",
        "POST",
        "/api/predictions/",
        {
            "market": "pakistan",
            "job_title": "Python Developer",
            "job_description": (
                "Python developer with FastAPI, Django, "
                "SQL and machine learning experience."
            )
        }
    ),

    (
        "Global ML Prediction",
        "POST",
        "/api/predictions/",
        {
            "market": "global",
            "job_title": "Software Engineer",
            "job_description": ""
        }
    )
]


def run_test(test_case):

    global passed, failed

    name = test_case[0]
    method = test_case[1]
    endpoint = test_case[2]

    payload = (
        test_case[3]
        if len(test_case) == 4
        else None
    )

    url = BASE_URL + endpoint

    print(f"\nTesting: {name}")

    try:

        body = None

        headers = {
            "Accept": "application/json"
        }

        if payload is not None:

            body = json.dumps(payload).encode("utf-8")

            headers["Content-Type"] = "application/json"

        request = urllib.request.Request(
            url,
            data=body,
            headers=headers,
            method=method
        )

        with urllib.request.urlopen(
            request,
            timeout=60
        ) as response:

            status_code = response.status

            response_body = response.read().decode("utf-8")

        result = json.loads(response_body)

        success = status_code == 200

        # Additional health-check validation
        if name == "Health Check":

            datasets = result.get("datasets", {})
            models = result.get("models", {})

            required_checks = [
                datasets.get("pakistan"),
                datasets.get("global"),
                models.get("pakistan"),
                models.get("global")
            ]

            success = success and all(
                value is True for value in required_checks
            )

        # Additional ML prediction validation
        if "ML Prediction" in name:

            success = (
                success
                and result.get("status") == "success"
                and bool(result.get("predicted_class"))
            )

        if success:

            passed += 1
            print(f"PASS: {name} | HTTP {status_code}")

        else:

            failed += 1
            print(f"FAIL: {name} | HTTP {status_code}")
            print("Response:", result)

    except urllib.error.HTTPError as error:

        failed += 1

        print(
            f"FAIL: {name} | HTTP {error.code}"
        )

        print(
            "Error:",
            error.read().decode("utf-8", errors="replace")
        )

    except Exception as error:

        failed += 1

        print(f"FAIL: {name}")
        print("Error:", str(error))


def main():

    global passed, failed

    print("=" * 65)
    print("AI JOB MARKET INTELLIGENCE")
    print("BACKEND API END-TO-END SMOKE TEST")
    print("=" * 65)

    print("\nBackend:", BASE_URL)

    for test_case in TEST_CASES:

        run_test(test_case)

    print("\n" + "=" * 65)
    print("FINAL TEST REPORT")
    print("=" * 65)

    print(f"Total Tests : {passed + failed}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")

    if failed == 0:

        print("\nRESULT: ALL API TESTS PASSED")

    else:

        print("\nRESULT: SOME API TESTS FAILED")
        print("Check the error messages above.")

    print("=" * 65)

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
