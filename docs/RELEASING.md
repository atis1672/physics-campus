# Sürüm çıkarma / Making a release

Bu adımlar yalnız sürüm günü, depo sahibinin kararıyla atılır. Sürüm etiketi (`v*`) gönderilince GitHub Windows kurulum
dosyasını yapar, sınar ve Releases sayfasında yayımlar; Zenodo o sürüme bir DOI verir. Etiket geri alınamaz gibi düşünün.

1. `lab_common/version.py` ve `pyproject.toml` sürümü aynı olmalı (test_packaging denetler).
2. Bütün testler geçmeli: `python tests/run_all.py`, GitHub'daki son çalıştırma yeşil olmalı.
3. Tarihi yazın (yalnız CHANGELOG.md ve CITATION.cff değişir):
   `python tools/release.py 1.1.0 YYYY-AA-GG`, sonra `python tools/release.py --check 1.1.0` "ready" demeli.
4. Commit, `v1.1.0` etiketi, ikisini birden gönderin. Yayın iş akışı `--check`'i yeniden çalıştırır; tutmazsa yayımlamaz.
5. Zenodo yeni sürümün DOI'sini verdikten sonra README'deki DOI satırına bu sürümün DOI'sini ekleyin (bütün sürümlerin DOI'si
   değişmez).

These steps are taken only on the day of a release, by the owner's decision. When a version tag (`v*`) is pushed, GitHub builds
the Windows installer, tests it and publishes it on the Releases page; Zenodo gives that version a DOI. Treat a tag as final.

1. `lab_common/version.py` and `pyproject.toml` must give the same version (test_packaging checks this).
2. All tests pass: `python tests/run_all.py`, and the last run on GitHub is green.
3. Write the date (only CHANGELOG.md and CITATION.cff change):
   `python tools/release.py 1.1.0 YYYY-MM-DD`, then `python tools/release.py --check 1.1.0` must say "ready".
4. Commit, tag `v1.1.0`, push both. The release workflow runs `--check` again and does not publish if it fails.
5. Once Zenodo has given the new version its DOI, add that DOI to the DOI line of the README (the all-versions DOI stays).
