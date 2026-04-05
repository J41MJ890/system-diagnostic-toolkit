import argparse, json
from parser import parse_logs
from analyzer import analyze_logs
from ai_analyzer import ai_analyze
from utils import color_text

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", default="data/sample_logs.txt")
    p.add_argument("--ai", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--output")
    args = p.parse_args()

    logs = parse_logs(args.file)
    results = analyze_logs(logs)

    print("\n=== REPORT ===\n")

    for r in results:
        print(f"{r['error']} | {color_text(r['severity'], r['severity'])} | {r['score']}%")

    if args.ai:
        print("\n=== AI ===\n")
        for i in ai_analyze(logs):
            print(i)

    if args.output:
        with open(args.output, "w") as f:
            json.dump(results, f, indent=4)

if __name__ == "__main__":
    main()
