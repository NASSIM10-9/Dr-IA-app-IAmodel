import os
import sys
import requests
from pathlib import Path


def ensure_api_key() -> str:
    api_key = os.getenv("PEXELS_API_KEY", "").strip()
    if not api_key and len(sys.argv) > 1:
        api_key = sys.argv[1].strip()
    if not api_key:
        raise SystemExit("PEXELS_API_KEY not set. Set env var or pass as first arg.")
    return api_key


def download_pexels_images(api_key: str, query: str, out_dir: Path, per_page: int = 10) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    headers = {"Authorization": api_key}
    url = "https://api.pexels.com/v1/search"
    params = {
        "query": query,
        "per_page": per_page,
        "orientation": "landscape",
        "size": "large",
    }
    resp = requests.get(url, headers=headers, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    saved: list[Path] = []
    for i, photo in enumerate(data.get("photos", []), 1):
        src = photo.get("src", {}).get("large") or photo.get("src", {}).get("original")
        if not src:
            continue
        img = requests.get(src, timeout=30)
        img.raise_for_status()
        fname = f"{query.replace(' ', '_')}_{i}.jpg"
        fpath = out_dir / fname
        with open(fpath, "wb") as f:
            f.write(img.content)
        saved.append(fpath)
    return saved


def main():
    api_key = ensure_api_key()
    project_root = Path(__file__).resolve().parents[1]
    samples_root = project_root / "assets" / "samples"

    targets: dict[str, list[str]] = {
        str(samples_root / "hospitals"): [
            "hospital exterior",
            "clinic building",
        ],
        str(samples_root / "doctors"): [
            "doctor portrait",
            "medical team hospital",
        ],
        str(samples_root / "dermatology"): [
            "skin lesion clinical",
            "dermatology examination",
        ],
        str(samples_root / "pharmacy"): [
            "pharmacy interior",
            "pharmacist counter",
        ],
    }

    total = 0
    for out_dir, queries in targets.items():
        out_path = Path(out_dir)
        for q in queries:
            saved = download_pexels_images(api_key, q, out_path, per_page=6)
            total += len(saved)
            print(f"Saved {len(saved)} images for '{q}' → {out_path}")

    print(f"Done. Total images saved: {total}. Root: {samples_root}")


if __name__ == "__main__":
    main()


