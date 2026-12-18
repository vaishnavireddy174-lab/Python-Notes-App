
import argparse
import json
import urllib.request
import urllib.error
import uuid
import sys


def request(method, url, data=None):
    body = None

    headers = {}

    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(
        url,
        data=body,
        headers=headers,
        method=method
    )

    try:
        with urllib.request.urlopen(req) as response:
            return response.status, json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as error:
        response_body = error.read().decode("utf-8")
        try:
            result = json.loads(response_body)
        except json.JSONDecodeError:
            result = {}

        return error.code, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--base",
        default="http://127.0.0.1:5000"
    )
    parser.add_argument(
        "--after-restart",
        action="store_true"
    )

    args = parser.parse_args()
    base = args.base.rstrip("/")

    passed = 0
    failed = 0

    def check(name, condition):
        nonlocal passed, failed

        if condition:
            print("PASS:", name)
            passed += 1
        else:
            print("FAIL:", name)
            failed += 1

    # Check server connection
    try:
        status, notes = request("GET", base + "/notes")
    except Exception as error:
        print("Cannot connect to server:", error)
        sys.exit(1)

    check("GET /notes returns 200", status == 200)
    check("GET /notes returns a list", isinstance(notes, list))

    if status != 200 or not isinstance(notes, list):
        sys.exit(1)

    # Test empty note rejection
    if not args.after_restart:
        status, result = request(
            "POST",
            base + "/notes",
            {"text": "   "}
        )

        check(
            "Empty note rejected with HTTP 400",
            status == 400
        )

        # Save two test notes
        marker = "check-" + uuid.uuid4().hex[:8]
        first = marker + "-first"
        second = marker + "-second"

        status1, result1 = request(
            "POST",
            base + "/notes",
            {"text": first}
        )

        status2, result2 = request(
            "POST",
            base + "/notes",
            {"text": second}
        )

        check("First note saved with HTTP 201", status1 == 201)
        check("Second note saved with HTTP 201", status2 == 201)

        status, notes = request("GET", base + "/notes")

        texts = [note.get("text") for note in notes]

        check(
            "Newest note appears first",
            len(texts) >= 2
            and texts.index(second) < texts.index(first)
        )

        print("\nRemember this test marker:", marker)
        print("Restart Flask, then run:")
        print("python check_notes.py --after-restart")

    else:
        # Check notes saved by the first checker run
        check_notes = [
            note for note in notes
            if str(note.get("text", "")).startswith("check-")
        ]

        check(
            "Test notes still exist after server restart",
            len(check_notes) >= 2
        )

    print("\nResults:", passed, "passed,", failed, "failed")

    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
