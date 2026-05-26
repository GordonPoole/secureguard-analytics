import sys
import json
from core import SecureGuardEngine

def render_cli_chart(score: int) -> str:
    bar_width = 20
    filled = int(round(bar_width * score / 100))
    if score < 45:
        color = "\033[91m"
    elif score < 75:
        color = "\033[93m"
    else:
        color = "\033[92m"
    bar = '█' * filled + '░' * (bar_width - filled)
    return f"[{color}{bar}\033[0m] {score}/100"

def main():
    engine = SecureGuardEngine()
    print("\n\033[96m" + "="*55)
    print("   SECUREGUARD // CRYPTOGRAPHIC & API TOKEN ANALYSER  ")
    print("="*55 + "\033[0m")
    if len(sys.argv) > 1:
        target_string = sys.argv[1]
    else:
        target_string = input("➔ Enter Token, Secret, or Password to Audit: ")
    if not target_string.strip():
        print("\033[91m[!] Error: Evaluation target cannot be empty.\033[0m\n")
        sys.exit(1)
    analysis_report = engine.analyze(target_string)
    print(f"\n[•] Security Tier:  {analysis_report['rating']}")
    print(f"[•] Entropy Metric: {analysis_report['metrics']['shannon_entropy_bits']} bits")
    print(f"[•] Metrics Chart:  {render_cli_chart(analysis_report['security_score'])}")
    print("\n[+] Structured JSON Analysis Output Payload:")
    print(json.dumps(analysis_report, indent=4))
    print("\033[96m" + "="*55 + "\033[0m\n")

if __name__ == "__main__":
    main()