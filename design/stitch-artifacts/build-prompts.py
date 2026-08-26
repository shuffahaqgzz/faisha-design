#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

# ─── How to run ───
# 1. Install uv (if not installed):
#      curl -LsSf https://astral.sh/uv/install.sh | sh
# 2. Run directly (no venv or pip install needed):
#      uv run /tmp/opencode/build-prompts.py
# 3. Or make executable and run:
#      chmod +x /tmp/opencode/build-prompts.py && /tmp/opencode/build-prompts.py
# ──────────────────

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from collections.abc import Mapping
from typing import Final

REPO_ROOT: Final = Path("/home/infra/faisha-design")
REGISTRY_PATH: Final = REPO_ROOT / "design/base-screen-registry.json"
SPEC_NAV_PATH: Final = REPO_ROOT / "design/stitch-artifacts/spec-nav.txt"
OUTPUT_DIR: Final = Path("/tmp/opencode/prompts")
MAX_PROMPT_CHARS: Final = 1_500

ORPHAN_LABELS: Final = (
    "020", "021", "022", "023", "024", "025", "026", "027", "028", "030",
    "032", "033", "034", "035", "036", "037", "039", "040", "041", "042",
    "044", "045", "047", "048", "049", "050", "051", "052", "054", "055",
    "056", "057", "058", "060", "063", "064", "066", "067", "067bonus",
    "068", "069", "070", "072", "073", "074", "075", "076", "077", "078",
    "079", "083", "084", "085", "086", "087", "088", "089", "093", "094",
    "095", "097", "098", "099", "101", "102", "103",
)

QUESTION_LAYERS: Final = {
    47: "Identitas", 48: "Emosi", 49: "Pola Pikir", 50: "Energi",
    51: "Perilaku", 52: "Kebutuhan", 53: "Visi",
}

AREA_SECTIONS: Final = {
    "SHOP": "filter/sort controls, applied chips, result count, product grid",
    "RITUAL": "use ritual family layout below",
    "SIGNATURE": "collection story, six scent directions, formats, product matches",
    "PDP": "use PDP family layout below",
    "BUNDLE": "product selection, live stock/price summary, completion action",
    "CART": "cart items, quantity/coupon controls, totals, recommendations, checkout CTA",
    "CHECKOUT": "checkout stepper, populated form, order summary, consent and CTA",
    "PAYMENT": "payment status, order summary, safe retry/support action",
    "ORDER": "order confirmation/status timeline, shipment detail, next action",
    "ASSESS": "assessment intro/question/status, guidance, primary/recovery action",
    "RESULT": "THE NURTURER insight, recommendation detail, primary/recovery action",
    "AUTH": "centered auth card, fields/status, primary and recovery actions",
    "DASH": "account header, result/ritual overview, relevant actions",
    "ACCOUNT": "account content, populated detail/form, status and actions",
    "REWARDS": "Soul Petals overview/ledger, status explanation, disabled future action",
    "COMMUNITY": "community content, participation status, guidelines and action",
    "ACADEMY": "course/module content, progress or enrollment status, action",
    "JOURNAL": "private journal content/editor, metadata insight, save/recovery action",
    "ADMIN": "admin filters/table or detail, operational status, audited action",
    "STATE": "labeled state examples, usage guidance, accessible recovery behavior",
    "UTILITY": "labeled overlay variants, keyboard/focus behavior, usage guidance",
    "SYSTEM": "labeled system variants, freshness/status copy, recovery actions",
}

SAMPLE_DATA: Final = (
    "Sample Data: Nadia Prameswari; nadia@email.com; FAI-2026-030841; "
    "Rp 685.600; THE NURTURER; Calm Morning Candle Rp 189.000; "
    "Rani - Support Lead; FAI-RES-8841."
)


@dataclass(frozen=True, slots=True)
class Screen:
    seq: int
    base_id: str
    area: str
    screen: str
    title: str
    route: str
    states: str
    notes: str


@dataclass(frozen=True, slots=True)
class ContractError(Exception):
    detail: str

    def __str__(self) -> str:
        return self.detail


def load_screens() -> Mapping[int, Screen]:
    payload = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    screens = {
        record["seq"]: Screen(
            seq=record["seq"],
            base_id=record["base_id"],
            area=record["area"],
            screen=record["screen"],
            title=record["title_id"],
            route=record["route"],
            states=record["states"],
            notes=record["notes"],
        )
        for record in payload["records"]
    }
    if len(screens) != 103:
        raise ContractError(f"Expected 103 registry screens, found {len(screens)}")
    return screens


def storefront_chrome(spec_nav: str) -> str:
    markers = (
        "bg-[#FAF3EE]/85", "h-20", "text-[#5B4750]", "#F7F1EE",
        "[icon Profile] [icon Cart]", "Beranda, Shop, Rituals, The Journey, Journal",
    )
    missing = [marker for marker in markers if marker not in spec_nav]
    if missing:
        raise ContractError(f"SPEC-NAV missing markers: {', '.join(missing)}")
    return (
        "Chrome: storefront SPEC-NAV. Header[sticky top-0 z-50 bg-[#FAF3EE]/85 "
        "backdrop-blur-md border-b border-[#BDA494]/20 h-20 px-8 flex items-center "
        "justify-between]; wordmark left[font-serif text-2xl tracking-wider "
        "text-[#47312E]]:ITS FAISHA(TM); nav center[hidden md:flex gap-8 uppercase "
        "text-xs tracking-widest text-[#5B4750]]:Beranda|Shop|Rituals|The Journey|Journal; "
        "right[flex items-center gap-4]:[Profile][Cart], no text CTA; primary[h-12 "
        "bg-[#5B4750] text-[#FAF3EE] px-6 font-medium text-sm flex items-center "
        "justify-center]; footer[bg-[#F7F1EE] text-[#47312E] py-16 px-8 border-t "
        "border-[#BDA494]/20]:4 cols Shop|Sanctuary|Bantuan|Legal + brand/copyright."
    )


def compact_storefront_chrome() -> str:
    return (
        "Chrome: storefront SPEC-NAV. Sticky header top-0 z-50 bg-[#FAF3EE]/85 "
        "backdrop-blur-md border-[#BDA494]/20 h-20 px-8; wordmark left. Center nav "
        "hidden md:flex gap-8 uppercase text-xs tracking-widest text-[#5B4750]: Beranda, "
        "Shop, Rituals, The Journey, Journal. Right [Profile][Cart], no text CTA. Primary "
        "h-12 bg-[#5B4750] text-[#FAF3EE]. Footer bg-[#F7F1EE] text-[#47312E] py-16 "
        "px-8, 4 cols Shop/Sanctuary/Bantuan/Legal + brand/copyright."
    )


def chrome_for(screen: Screen, spec_nav: str) -> str:
    seq = screen.seq
    if seq <= 46 or 55 <= seq <= 64 or 83 <= seq <= 87:
        return storefront_chrome(spec_nav)
    if 47 <= seq <= 53:
        number = seq - 46
        layer = QUESTION_LAYERS[seq]
        return (
            f'Chrome: Minimal logo top-left, progress bar top-center "Pertanyaan {number} '
            f'dari 7 (Layer: {layer})". Layout: Single centered card (max-w-2xl), 4 '
            'single-select radio options with border, bottom bar with Secondary "Sebelumnya" '
            '(outline) dan Primary "Lanjut" (solid #5B4750). Top-right: <button '
            'class="h-9 px-4 text-xs bg-[#5B4750] text-[#FAF3EE] rounded">Simpan & '
            'Keluar</button>. No navbar/footer.'
        )
    if seq == 54:
        return "Chrome: assessment minimal, logo top-left + progress stepper + CTA header; no navbar/footer."
    if 65 <= seq <= 70:
        return "Chrome: auth minimal, logo ITS FAISHA(TM) centered; no navbar/footer. Layout: centered max-w-md card."
    if 71 <= seq <= 82 or 88 <= seq <= 90:
        return (
            "Chrome: dashboard sidebar + header akun Nadia; no storefront navbar/footer. "
            "Layout: 240px left sidebar with 7 menu items (Dashboard, Hasil Saya, Ritual Saya, "
            "Pesanan, Rewards, Wishlist, Pengaturan) + main content area."
        )
    if 91 <= seq <= 94:
        return "Chrome: admin console sidebar/topbar + akun Rani - Support Lead; no storefront navbar/footer."
    return "Chrome: library grid + design-system documentation header; no storefront navbar/footer."


def governance_for(screen: Screen) -> str:
    rules = {
        "PDP": "truthful stock/CTA; pre-order requires acknowledgement",
        "CART": "totals reconcile through checkout; preserve cart on payment failure",
        "CHECKOUT": "truthful totals; marketing opt-in separate from transaction consent",
        "PAYMENT": "prevent duplicate payment; preserve input/cart and provide safe recovery",
        "ORDER": "truthful order/shipping status and a clear support/recovery path",
        "ASSESS": "reflective, non-diagnostic language; deterministic result; preserve answers",
        "RESULT": "non-diagnostic/symbolic language; privacy-safe sharing; no raw scores",
        "AUTH": "privacy-safe auth, accessible recovery, no account enumeration",
        "REWARDS": "Soul Petals R1 ledger-only; no redemption, value, or public tier",
        "JOURNAL": "private by default; no AI processing of raw journal text",
        "ADMIN": "mask email without asterisks; no raw answers; audited actor/reason/timestamp",
        "STATE": "no dark patterns or dead ends; accessible labeled recovery paths",
        "UTILITY": "ESC closes overlays and returns focus; label destructive confirmation neutrally",
        "SYSTEM": "no dead ends; explain status and provide an accessible recovery path",
    }
    return rules.get(screen.area, "accessible states, truthful copy, and a clear recovery path")


def build_prompt(label: str, source: Screen, spec_nav: str) -> str:
    bonus = label == "067bonus"
    title = "Tautan Terkirim" if bonus else source.title
    route = "/auth/forgot-password/sent" if bonus else source.route
    states = "submitted" if bonus else source.states
    sections = AREA_SECTIONS[source.area]
    if label == "067":
        sections = "email input form, send-link CTA, support and back-to-login actions"
    if bonus:
        sections = "success confirmation, inbox/spam guidance, resend/support and back-to-login actions"

    visual_state = (
        "Visual State: Render grid library Design System yang menampilkan semua variasi state "
        f"berdampingan dalam card berlabel: {states}."
        if source.seq >= 95
        else "Visual State: Render halaman dalam keadaan aktif dan terisi untuk customer Nadia "
        "Prameswari. Tampilkan affordance interaktif yang mengindikasikan kesiapan transisi ke "
        f"state lain: {states}."
    )
    extras: list[str] = []
    if 22 <= source.seq <= 26:
        extras.append("Layout: hero banner + routine steps vertical timeline + product carousel. Sticky ritual CTA bottom.")
    if 28 <= source.seq <= 32:
        extras.append("Layout: 2-column grid (55% gallery left + thumbnail strip, 45% detail right). Breadcrumb: Beranda > Shop > [Category] > [Product]. Sticky CTA block with quantity + primary button. Accordion tabs: Deskripsi, Profil Aroma, Cara Penggunaan, Pengiriman.")
    if label == "067":
        extras.append("Single State: Form input email lupa kata sandi (sebelum submit).")
    if bonus:
        extras.append("Single State: Layar konfirmasi tautan berhasil dikirim (setelah submit).")
    if label == "034":
        extras.append("Rapatkan jarak navbar ke breadcrumb; isi area bawah foto produk dengan card rekomendasi produk pelengkap Nadia Prameswari.")

    lines = [
        "Brief: Desktop 1440px; Bahasa Indonesia. ITS FAISHA(TM), premium Indonesian wellness brand; Soulful Sanctuary: warm, calm, editorial.",
        f'Screen: {source.base_id} {source.area}/{source.screen}; Page "{title}"; route {route}.',
        chrome_for(source, spec_nav),
        f"Sections: {sections}.",
        *extras,
        SAMPLE_DATA,
        visual_state,
        f"Registry Rule: {source.notes}",
        f"Governance: {governance_for(source)}.",
    ]
    prompt = "\n".join(lines)
    if len(prompt) > MAX_PROMPT_CHARS and (
        source.seq <= 46 or 55 <= source.seq <= 64 or 83 <= source.seq <= 87
    ):
        lines[2] = compact_storefront_chrome()
        prompt = "\n".join(lines)
    return prompt


def validate_prompt(label: str, source: Screen, prompt: str) -> None:
    required = (
        "Brief:", "Screen:", "Chrome:", "Sections:", "Sample Data:", "Visual State:",
        "Registry Rule:", "Governance:", "ITS FAISHA(TM)", "Nadia Prameswari",
        "nadia@email.com", "FAI-2026-030841", "Rp 685.600", "THE NURTURER",
        source.states if label != "067bonus" else "submitted",
    )
    missing = [item for item in required if item not in prompt]
    if missing:
        raise ContractError(f"{label}: missing required content: {', '.join(missing)}")
    if len(prompt) > MAX_PROMPT_CHARS:
        raise ContractError(f"{label}: {len(prompt)} chars exceeds {MAX_PROMPT_CHARS}")
    if "ITS FAISHA(R)" in prompt or "ITS FAISHA®" in prompt:
        raise ContractError(f"{label}: forbidden registered wordmark")
    lowered = prompt.lower()
    if "danger zone" in lowered or "hapus permanen" in lowered or re.search(r"\w\*+\w*@", prompt):
        raise ContractError(f"{label}: known Stitch content trigger remains")


def main() -> None:
    screens = load_screens()
    spec_nav = SPEC_NAV_PATH.read_text(encoding="utf-8")
    prompts = {
        label: build_prompt(label, screens[int(label[:3])], spec_nav)
        for label in ORPHAN_LABELS
    }
    if len(prompts) != 66:
        raise ContractError(f"Expected 66 prompts, built {len(prompts)}")
    for label, prompt in prompts.items():
        validate_prompt(label, screens[int(label[:3])], prompt)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for old_file in OUTPUT_DIR.iterdir():
        if old_file.is_dir():
            raise ContractError(f"Unexpected directory in output: {old_file}")
        old_file.unlink()
    for label, prompt in prompts.items():
        (OUTPUT_DIR / f"{label}.txt").write_text(prompt, encoding="utf-8")

    lengths = [len(prompt) for prompt in prompts.values()]
    print(f"Generated {len(prompts)} prompts in {OUTPUT_DIR}")
    print(f"Character range: {min(lengths)}-{max(lengths)} (limit {MAX_PROMPT_CHARS})")


if __name__ == "__main__":
    main()
