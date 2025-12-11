import argparse
import json
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()


from llm_eval.loader import load_json
from llm_eval.evaluator import evaluate_conversation


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="BeyondChats LLM evaluation pipeline")
    parser.add_argument("--chat", required=True, help=r"C:\Users\dines\Downloads\beyondchats-llm-eval\beyondchats-llm-eval\sample-chat-conversation-02.json")
    parser.add_argument("--context", required=True, help=r"C:\Users\dines\Downloads\beyondchats-llm-eval\beyondchats-llm-eval\sample_context_vectors-02.json")
    parser.add_argument(
        "--output",
        default="evaluation_report.json",
        help="Where to save the evaluation report JSON.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    chat_data = load_json(args.chat)
    context_data = load_json(args.context)

    report = evaluate_conversation(chat_data, context_data)

    out_path = Path(args.output)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"Evaluation complete. Report saved to {out_path}")


if __name__ == "__main__":
    main()
