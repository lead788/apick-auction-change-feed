#!/usr/bin/env python3
"""경매 신규·변경 피드 수집 — 지정 시각 이후 새로 나오거나 바뀐 경매 물건을 기록 순서대로 받아 신규·변경·매각·유찰 유형별로 정리합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
