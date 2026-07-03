import sys
import json


def main():
    if len(sys.argv) != 4:
        print("Must be 3 args: values.json, tests.json, report.json")
        return

    f_values, f_tests, f_report = sys.argv[1:]

    with open(f_values, 'r', encoding='utf-8') as f:
        data_values = json.load(f)

    with open(f_tests, 'r', encoding='utf-8') as f:
        data_tests = json.load(f)

    vals = {val["id"]: val["value"] for val in data_values["values"]}

    def insert_value(tests):
        for test in tests:
            if test["id"] in vals and "value" in test:
                test["value"] = vals[test["id"]]

            if "values" in test:
                insert_value(test["values"])

    insert_value(data_tests["tests"])

    with open(f_report, 'w', encoding='utf-8') as f:
        json.dump(data_tests, f, ensure_ascii=False, indent=2)
    

if __name__ == '__main__':
    main()

