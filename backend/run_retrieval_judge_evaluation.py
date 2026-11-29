"""Run LLM-as-a-judge evaluation over retrieved paper chunks."""

import argparse
import os
from pathlib import Path
import sys

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR / "src"))
load_dotenv(BACKEND_DIR / ".env")


def main() -> None:
    parser = argparse.ArgumentParser(description="Judge hybrid paper retrieval relevance.")
    parser.add_argument("--dataset", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--cache", type=Path, default=None)
    parser.add_argument("--k", type=int, default=5)
    parser.add_argument(
        "--rerank", action=argparse.BooleanOptionalAction, default=None,
        help="Enable or disable the configured cross-encoder reranker; default uses backend/.env.",
    )
    parser.add_argument(
        "--judge-model", type=str, default=None,
        help="Override GROQ_CHAT_MODEL for this evaluation run.",
    )
    args = parser.parse_args()

    if args.rerank is not None:
        os.environ["RERANKER_ENABLED"] = "true" if args.rerank else "false"
    if args.judge_model:
        os.environ["GROQ_CHAT_MODEL"] = args.judge_model

    # Import after CLI overrides so config.py sees this run's reranker setting.
    from src.evaluation.llm_retrieval_eval import (  # noqa: PLC0415
        DEFAULT_CACHE_PATH,
        DEFAULT_REPORT_PATH,
        run_llm_retrieval_evaluation,
        render_retrieval_judge_report,
    )
    from src.evaluation.router_eval import (  # noqa: PLC0415
        DEFAULT_DATASET_PATH,
        load_evaluation_dataset,
    )

    dataset_path = args.dataset or DEFAULT_DATASET_PATH
    report_path = args.output or DEFAULT_REPORT_PATH
    cache_path = args.cache or DEFAULT_CACHE_PATH
    records = load_evaluation_dataset(dataset_path)
    summary = run_llm_retrieval_evaluation(
        records,
        k=args.k,
        cache_path=cache_path,
        judge_model=args.judge_model,
    )
    report = render_retrieval_judge_report(summary, dataset_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding="utf-8")
    print(
        report.encode("ascii", errors="backslashreplace").decode("ascii")
    )
    print(f"Report written to: {report_path}")


if __name__ == "__main__":
    main()
