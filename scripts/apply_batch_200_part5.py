# -*- coding: utf-8 -*-
"""將第五批 200 個候選單字資料套用至 vocabulary-bank.json 並驗證。"""

from __future__ import annotations

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
NOTES_DIR = ROOT / "多益高頻單字"
BANK_PATH = NOTES_DIR / "vocabulary-bank.json"

from batch200_9a import BATCH_9A
from batch200_9b import BATCH_9B
from batch200_10a import BATCH_10A
from batch200_10b import BATCH_10B

COMBINED_DATA = {**BATCH_9A, **BATCH_9B, **BATCH_10A, **BATCH_10B}


def valid_roots(value) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    return isinstance(value, list) and len(value) > 0 and all(isinstance(r, str) and r.strip() for r in value)


def validate_batch_data():
    print(f"Checking batches counts: 9A={len(BATCH_9A)}, 9B={len(BATCH_9B)}, 10A={len(BATCH_10A)}, 10B={len(BATCH_10B)}")
    assert len(BATCH_9A) == 50, f"BATCH_9A expected 50, got {len(BATCH_9A)}"
    assert len(BATCH_9B) == 50, f"BATCH_9B expected 50, got {len(BATCH_9B)}"
    assert len(BATCH_10A) == 50, f"BATCH_10A expected 50, got {len(BATCH_10A)}"
    assert len(BATCH_10B) == 50, f"BATCH_10B expected 50, got {len(BATCH_10B)}"
    assert len(COMBINED_DATA) == 200, f"Expected 200 distinct words, got {len(COMBINED_DATA)}"

    for word, data in COMBINED_DATA.items():
        assert data.get("phonetic"), f"Missing phonetic for {word}"
        assert data.get("pos"), f"Missing pos for {word}"
        assert data.get("meaning"), f"Missing meaning for {word}"
        ex = data.get("example")
        assert isinstance(ex, dict) and ex.get("en") and ex.get("zh"), f"Missing example en/zh for {word}"
        assert data.get("mnemonic"), f"Missing mnemonic for {word}"
        colloc = data.get("collocations")
        assert isinstance(colloc, list) and len(colloc) >= 2, f"Collocations invalid for {word}"
        if "roots" in data:
            assert valid_roots(data["roots"]), f"Roots invalid for {word}"
    print("All batch word fields strictly validated!")


def main():
    validate_batch_data()

    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    words = bank["words"]
    total_before = len(words)
    candidates_before = sum(1 for w in words if w.get("status") == "candidate")
    ready_before = sum(1 for w in words if w.get("status") == "ready")

    print(f"Before update -> Total: {total_before}, Candidates: {candidates_before}, Ready: {ready_before}")

    updated_count = 0
    for w in words:
        word = w["word"]
        if word in COMBINED_DATA:
            if w.get("status") == "ready":
                print(f"WARNING: {word} is already ready! Skipping to prevent overwrite.")
                continue
            data = COMBINED_DATA[word]

            # 保持原始不可修改欄位
            # id, word, lemma, level, orderInLevel, sourceList, sourceRank, wordForms, reviewDefaults, sourceRefs
            w["phonetic"] = data["phonetic"]
            w["pos"] = data["pos"]
            w["meaning"] = data["meaning"]
            w["topics"] = data["topics"]
            w["tags"] = data["tags"]
            w["example"] = data["example"]
            w["mnemonic"] = data["mnemonic"]
            w["collocations"] = data["collocations"]
            w["status"] = "ready"
            if "roots" in data:
                w["roots"] = data["roots"]
            updated_count += 1

    print(f"Successfully updated {updated_count} candidate words to ready.")
    assert updated_count == 200, f"Expected to update 200 candidates, but updated {updated_count}"

    # 寫回檔案 (確保 UTF-8 且格式縮排一致)
    BANK_PATH.write_text(json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("vocabulary-bank.json successfully written.")

    # 統計更新後現況
    verify_bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    v_words = verify_bank["words"]
    ready_after = sum(1 for w in v_words if w.get("status") == "ready")
    candidates_after = sum(1 for w in v_words if w.get("status") == "candidate")
    print(f"After update -> Total: {len(v_words)}, Ready: {ready_after}, Candidates: {candidates_after}")
    assert ready_after == ready_before + 200, f"Expected {ready_before + 200} ready words, got {ready_after}"
    assert candidates_after == candidates_before - 200, f"Expected {candidates_before - 200} candidate words, got {candidates_after}"


if __name__ == "__main__":
    main()
