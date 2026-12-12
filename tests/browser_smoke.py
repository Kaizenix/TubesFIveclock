"""Smoke test Chromium pada server demo yang sudah berjalan."""
import argparse
import csv
import io
from pathlib import Path

import cv2
from playwright.sync_api import expect, sync_playwright


def run_ufpr04(url, chromium_path, evidence, dataset):
    root = Path(__file__).resolve().parents[1]
    csv_path = root / "results/ufpr04_lengkap/prediksi_per_petak.csv"
    by_image = {}
    with csv_path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            by_image.setdefault(row["citra"], []).append(row)
    profiles = {}
    for rows in by_image.values():
        if rows[0]["kelompok"] == "tanggal_baru":
            profiles.setdefault(rows[0]["profil_roi"], rows)
    assert len(profiles) == 3
    assert len(by_image) == 3791
    methods = ("baseline", "klasik_lengkap", "tanpa_normalisasi", "tanpa_canny", "tanpa_morfologi", "hog_svm")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chromium_path)
        page = browser.new_page(viewport={"width": 1440, "height": 1050}, accept_downloads=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url)
        expect(page.locator("#frameSelect option")).to_have_count(3791)
        expect(page.locator("#modeDatasetBtn")).to_have_text("UFPR04 (28 petak)")
        expect(page.locator("#stageSlotSelect option")).to_have_count(28)
        for rows in profiles.values():
            local = rows[0]["citra"]
            page.select_option("#dateSelect", rows[0]["tanggal"])
            page.select_option("#frameSelect", local)
            expect(page.locator("#imageCaption")).to_contain_text(Path(local).name)
            expect(page.locator("#slotsTableBody tr")).to_have_count(28)
            for method in methods:
                response = page.request.post(
                    f"{url.rstrip('/')}/api/predict",
                    data={"local": local, "method": method, "stage_slot": "28"},
                )
                assert response.ok, response.text()
                result = response.json()
                assert result["stage_slot"] == "28"
                assert [(slot["slot"], slot["pred"]) for slot in result["slots"]] == [
                    (row["petak"], int(row[method])) for row in rows
                ]
                assert result["labeled_count"] == sum(bool(row["label_xml"]) for row in rows)
        print("PASS indeks 3.791 foto dan kecocokan API dengan CSV pada enam metode di tiga profil")

        page.locator('[data-tab="evalTab"]').click()
        expect(page.locator("#metricsHeading")).to_contain_text("Tanggal Baru")
        expect(page.locator("#frameComparisonHeader th")).to_have_count(29)
        page.locator('[data-tab="resultTab"]').click()
        if evidence:
            evidence.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=evidence / "demo_28_petak.png")
        with page.expect_download() as png:
            page.locator("#downloadPngBtn").click()
        assert png.value.path().read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        with page.expect_download() as downloaded:
            page.locator("#downloadCsvBtn").click()
        exports = list(csv.DictReader(io.StringIO(downloaded.value.path().read_text())))
        assert [row["petak"] for row in exports] == list(map(str, range(1, 29)))
        print("PASS ringkasan tanggal baru, perbandingan 28 petak, dan unduhan PNG/CSV")

        page.locator("#modeUploadBtn").click()
        page.select_option("#uploadProfile", rows[0]["profil_roi"])
        page.set_input_files("#fileInput", dataset / local)
        expect(page.locator("#metricMatch")).to_have_text("Unggahan")
        expect(page.locator("#slotsTableBody tr")).to_have_count(28)
        assert not errors, errors
        print("PASS unggahan foto memakai profil ROI yang dipilih")
        browser.close()


def run(url, chromium_path, evidence):
    if evidence:
        evidence.mkdir(parents=True, exist_ok=True)
    sample = Path(__file__).resolve().parents[1] / "data/images/2012-12-14_07_35_02.jpg"
    method_stages = {
        "klasik_lengkap": 7,
        "baseline": 4,
        "tanpa_normalisasi": 7,
        "tanpa_canny": 5,
        "tanpa_morfologi": 6,
        "hog_svm": 0,
    }

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=chromium_path)
        page = browser.new_page(viewport={"width": 1440, "height": 1050}, accept_downloads=True)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url)
        expect(page.locator("#frameSelect option")).to_have_count(36)
        expect(page.locator("#slotsTableBody tr")).to_have_count(4)
        expect(page.locator("#metricEmpty")).to_have_text("0 / 4")
        expect(page.locator("#gtHeader")).to_be_visible()
        print("PASS foto uji default, empat petak, dan label XML")

        page.select_option("#filterSelect", "rainy")
        expect(page.locator("#frameSelect option")).to_have_count(3)
        page.select_option("#frameSelect", "data/images/2012-12-14_08_50_04.jpg")
        expect(page.locator("#imageCaption")).to_contain_text("08_50_04")
        print("PASS pemilihan foto dan filter cuaca")

        page.locator('[data-tab="processTab"]').click()
        for method, stage_count in method_stages.items():
            page.select_option("#methodSelect", method)
            expect(page.locator("#patchesGrid img")).to_have_count(4)
            expect(page.locator("#stagesGrid img")).to_have_count(stage_count)
        page.select_option("#methodSelect", "klasik_lengkap")
        expect(page.locator("#stagesGrid img")).to_have_count(7)
        page.select_option("#stageSlotSelect", "4")
        expect(page.locator("#stagesGrid img")).to_have_count(7)
        if evidence:
            page.screenshot(path=evidence / "demo_tahapan.png", full_page=True)
        print("PASS enam pilihan dan visualisasi tahap yang sesuai")

        page.locator('[data-tab="evalTab"]').click()
        expect(page.locator("#metricsTableBody tr")).to_have_count(6)
        expect(page.locator("#frameComparisonBody tr")).to_have_count(7)
        expect(page.locator("#proposalTarget")).to_contain_text("belum tercapai")
        if evidence:
            page.screenshot(path=evidence / "demo_evaluasi.png", full_page=True)
        print("PASS ringkasan evaluasi dan perbandingan status foto yang sama")

        page.locator('[data-tab="resultTab"]').click()
        page.select_option("#methodSelect", "baseline")
        page.select_option("#frameSelect", "data/images/2012-12-14_07_35_02.jpg")
        expect(page.locator("#imageCaption")).to_contain_text("07_35_02")
        expect(page.locator("#slotsTableBody tr")).to_have_count(4)
        if evidence:
            page.screenshot(path=evidence / "demo_hasil.png")
        with page.expect_download() as png:
            page.locator("#downloadPngBtn").click()
        assert png.value.path().read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        with page.expect_download() as csv_download:
            page.locator("#downloadCsvBtn").click()
        contents = csv_download.value.path().read_text()
        exported = list(csv.DictReader(io.StringIO(contents)))
        assert len(exported) == 4 and "label_acuan" in exported[0]
        print("PASS unduhan PNG dan CSV berisi empat baris data")

        page.locator("#modeUploadBtn").click()
        expect(page.locator("#downloadCsvBtn")).to_be_disabled()
        page.set_input_files("#fileInput", sample)
        expect(page.locator("#metricMatch")).to_have_text("Unggahan")
        expect(page.locator("#gtHeader")).to_be_hidden()
        expect(page.locator("#metricEmpty")).to_have_text("4 / 4")
        ok, png = cv2.imencode(".png", cv2.imread(str(sample)))
        assert ok
        page.set_input_files("#fileInput", {"name": "contoh.png", "mimeType": "image/png", "buffer": png.tobytes()})
        expect(page.locator("#imageCaption")).to_contain_text("contoh.png")
        page.set_input_files("#fileInput", {"name": "invalid.jpg", "mimeType": "image/jpeg", "buffer": b"not a jpg"})
        expect(page.locator("#errorBox")).to_contain_text("JPG atau PNG")
        expect(page.locator("#downloadPngBtn")).to_be_disabled()
        assert not errors, errors
        print("PASS unggah, jumlah kosong, dan file tidak valid")
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://127.0.0.1:8000")
    parser.add_argument("--chromium")
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--dataset-ufpr04", type=Path, help="Jalankan uji mode 28 petak dengan folder UFPR04")
    args = parser.parse_args()
    if args.dataset_ufpr04:
        run_ufpr04(args.url, args.chromium, args.evidence, args.dataset_ufpr04)
    else:
        run(args.url, args.chromium, args.evidence)
