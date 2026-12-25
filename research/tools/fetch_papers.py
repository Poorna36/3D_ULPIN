#!/usr/bin/env python3
"""Download open copies of papers that are not stored in this repository.

They go to research/papers/local/, which git ignores. Papers without an open copy are listed so
they can be requested through a library.
"""
import pathlib
import urllib.request

OUT = pathlib.Path(__file__).resolve().parents[1] / "papers" / "local"
OPEN = {
    "asghari2021": "https://www.mdpi.com/2073-445X/10/8/822/pdf",
    "biljecki2016errors": "https://repository.tudelft.nl/file/File_e3918732-14e5-4eee-8b65-9e8b837e0eee",
    "biljecki2018": "https://repository.tudelft.nl/file/File_626a9ea3-a381-4ee2-9862-3c8bfe8e81f0",
    "crosby2009": "https://www.usenix.org/legacy/event/sec09/tech/full_papers/crosby.pdf",
    "dodis2008": "https://arxiv.org/pdf/cs/0602007",
    "dolr_concept": "https://cdnbbsr.s3waas.gov.in/s3d69116f8b0140cdeb1f99a4d5096ffe4/uploads/2023/12/202312091505990787.pdf",
    "ghawana2019": "https://ris.utwente.nl/ws/files/237979065/Ghawana_2020_D_cadastres_in_india_examining_the_.pdf",
    "gupta2023": "https://www.fig.net/resources/proceedings/fig_proceedings/fig2023/papers/cinema11/CINEMA11_gupta_shekhawat_12107.pdf",
    "ilacg8": "https://iecex.com/dmsdocument/3485",
    "ilgar2024": "https://repository.tudelft.nl/file/File_de80c203-f29c-44a1-b7d8-40610b3317ae",
    "jcgm106": "https://www.oiml.org/en/files/pdf_g/g001-106-e12.pdf",
    "karki2013": "https://www.gdmc.nl/publications/2013/Digital_lodgement_3D_cadastral_plans.pdf",
    "koeva2019": "https://www.mdpi.com/2072-4292/11/17/1972/pdf",
    "lou2024geocp": "https://arxiv.org/pdf/2412.08661",
    "lou2026geocrc": "https://arxiv.org/pdf/2612.08360",
    "msd2024": "https://arxiv.org/pdf/2407.10121",
    "paudel2021": "https://arxiv.org/pdf/2108.05947",
    "peters2022": "https://arxiv.org/pdf/2201.01191",
    "roy2022": "https://repository.tudelft.nl/file/File_5cf6d01d-a383-4a3a-885d-fcb1cc5c83a9",
    "stoter2005": "https://gdmc.nl/publications/2005/Full_3D_cadastral_registration.pdf",
    "tasnim2026": "https://arxiv.org/pdf/2611.00037",
    "thompson2011": "https://repository.tudelft.nl/file/File_fdd6526e-0cbb-4b8f-bc53-a9f3ba55b571",
    "thompson2012": "https://repository.tudelft.nl/file/File_a83e45fe-dfe6-4958-9ea5-6e7c9753049c",
    "vucic2024": "https://repository.tudelft.nl/file/File_2479ae85-4843-44d0-8825-90f06661b47d",
    "xu2026": "https://arxiv.org/pdf/2509.16832",
    "zhu2025gba": "https://essd.copernicus.org/articles/17/6647/2025/essd-17-6647-2025.pdf",
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for key, url in OPEN.items():
        target = OUT / f"{key}.pdf"
        if target.exists():
            continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=120).read()
        except Exception as e:  # noqa: BLE001 - report and continue with the next paper
            print(f"{key}: {e}")
            continue
        if data[:4] != b"%PDF":
            print(f"{key}: the site did not return a PDF, open {url} in a browser")
            continue
        target.write_bytes(data)
        print(f"{key}: {len(data) // 1024} KB")


if __name__ == "__main__":
    main()
