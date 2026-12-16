"""Elle kaydedilmiş 1B sonuçlarından çevrimdışı Markdown raporu üretir."""

import argparse
import html
import json
import sys
from pathlib import Path

EXPECTED = {
    "T03": "DHCP ile 10.10.10.100–10.10.10.199/24, ağ geçidi 10.10.10.1, DNS 10.10.20.53",
    "T04": "http://10.10.20.53 üzerinden portal açılır",
    "T05": "http://portal.lab.test üzerinden aynı portal açılır",
}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Tekrarlanan JSON anahtarı: {key}")
        result[key] = value
    return result


def cell(value):
    text = html.escape(" ".join(value.split()))
    for char in "\\|`*_[]~":
        text = text.replace(char, "\\" + char)
    return text or "—"


def check_evidence(source, name):
    folder = source.parent
    if not name:
        return "Eksik", False
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or ":" in name or "\\" in name:
        raise ValueError("Kanıt yolu JSON klasörü içinde göreli olmalı.")
    try:
        target = (folder / path).resolve()
        if folder not in target.parents and target != folder:
            raise ValueError("Kanıt klasör dışına çıkamaz.")
        if target != source and target.is_file():
            with target.open("rb") as stream:
                if stream.read(1):
                    return cell(name), True
    except OSError:
        pass
    return f"{cell(name)} (geçerli kanıt bulunamadı)", False


def render(source):
    data = json.loads(source.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    if not isinstance(data, dict) or data.keys() != {"example", "client", "tests"}:
        raise ValueError("example, client ve tests alanları gerekli.")
    if type(data["example"]) is not bool or data["client"] not in ("PC-A", "PC-B"):
        raise ValueError("example true/false, client PC-A veya PC-B olmalı.")
    tests = data["tests"]
    if not isinstance(tests, dict) or tests.keys() - EXPECTED.keys():
        raise ValueError("tests yalnız T03, T04 ve T05 anahtarlarını kabul eder.")

    rows = []
    ready = True
    for test_id, expected in EXPECTED.items():
        row = tests.get(test_id, {"status": "NOT_RUN"})
        if not isinstance(row, dict) or row.keys() - {"status", "observed", "evidence"}:
            raise ValueError(f"{test_id}: geçersiz test alanı.")
        status = row.get("status")
        if status not in ("PASS", "FAIL", "NOT_RUN"):
            raise ValueError(f"{test_id}: geçersiz durum.")
        observed = row.get("observed", "")
        name = row.get("evidence", "")
        if not isinstance(observed, str) or not isinstance(name, str):
            raise ValueError(f"{test_id}: gözlem ve kanıt metin olmalı.")
        if status != "NOT_RUN" and not observed.strip():
            raise ValueError(f"{test_id}: gözlem gerekli.")
        evidence, found = check_evidence(source.resolve(), name.strip())
        ready = ready and status == "PASS" and found
        rows.append(f"| {test_id} | {expected} | {cell(observed)} | {status} | {evidence} |")

    verdict = "Teslime hazır" if ready else "Teslime hazır değil"
    title = "BranchReady · 1B kabul raporu"
    if data["example"]:
        title = "ÖRNEK · " + title
        verdict = "Örnek karar · " + verdict + " (gerçek ölçüm içermez)"
    return "\n".join([
        f"# {title}", "", f"**{verdict}**", "", f"Personel istemcisi · {data['client']}", "",
        "| Test | Beklenen | Gözlenen | Durum | Kanıt dosyası |",
        "| --- | --- | --- | --- | --- |", *rows, "",
        "Durumlar elle girildi. Araç kanıt dosyasının varlığını ve boş olmadığını "
        "kontrol eder. İçeriği ve gözlemi devralan kişi karşılaştırmalıdır.", "",
    ])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="UTF-8 JSON dosyası")
    parser.add_argument("-o", "--output", type=Path, help="Yeni Markdown dosyası")
    args = parser.parse_args(argv)
    try:
        report = render(args.source)
        if args.output:
            if args.output.suffix.lower() != ".md":
                raise ValueError("Çıktı uzantısı .md olmalı.")
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(report)
        else:
            sys.stdout.write(report)
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
