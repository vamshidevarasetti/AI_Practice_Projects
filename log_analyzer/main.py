import os
from agent import LogAnalyzerAgent

def main():
    log_file = "adaptive.log"
    if not os.path.exists(log_file):
        print(f"Log file {log_file} not found.")
        return

    with open(log_file, "r") as f:
        log_content = f.read()

    agent = LogAnalyzerAgent()
    feedback = agent.analyze(log_content)

    print("\n=== Analysis Report ===\n")
    print(feedback)

if __name__ == "__main__":
    main()
