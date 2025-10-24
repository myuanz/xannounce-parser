import json
from dataclasses import asdict
from pathlib import Path

from src.xparser import parse_title

data_dir = Path(__file__).parent / 'data'
title_parser_results_files = {
    'upbit': data_dir / 'title_parser_results_upbit.json',
}

def test_title_parser():
    for exchange, title_parser_results_file in title_parser_results_files.items():
        with open(title_parser_results_file, 'r') as f:
            test_cases = json.load(f)

        for title, expected in test_cases:
            result = parse_title(title)
            for coin in result.assets:
                if coin.name.isupper() and coin.symbol.isupper() and coin.name != coin.symbol:
                    assert False, coin
            result = asdict(result)

            assert result == expected, f"Expected {expected}, but got {result}"
