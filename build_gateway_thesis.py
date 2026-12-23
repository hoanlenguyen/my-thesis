"""Builds gateway_thesis.tex: the Oulu template preamble in gateway_preamble.tex (up to \\begin{document}) plus
gateway_body.tex, with \\parencite{...} and \\textcite{...} written out as APA author-year text (the template has no
biblatex)."""

import re
from pathlib import Path

HERE = Path(__file__).parent
AUTHORS = {  # key: (authors as cited, year)
    "ahmaditeshnizi2024": ("AhmadiTeshnizi et al.", "2024"),
    "arksey2005": ("Arksey \\& O'Malley", "2005"),
    "avepower2026": ("Avepower", "2026"),
    "energyauthority2025": ("Energy Authority", "2025"),
    "energyauthority2026": ("Energy Authority", "2026"),
    "eudir2019": ("Directive (EU) 2019/944", "2019"),
    "bdew2023": ("BDEW", "2023"),
    "beaudin2015": ("Beaudin \\& Zareipour", "2015"),
    "belcak2025": ("Belcak et al.", "2025"),
    "bischof2018":("Bischof et al.", "2018"),
    "blonsky2022": ("Blonsky et al.", "2022"),
    "bnetzaEEG": ("Bundesnetzagentur", "n.d."),
    "catapult2026": ("Energy Systems Catapult", "2026"),
    "cui2023": ("Cui et al.", "2023"),
    "dwd":("Deutscher Wetterdienst", "n.d."),
    "dong2025": ("Dong \\& Tran", "2025"),
    "elmakroum2026": ("El Makroum, Zwickl-Bernhard, \\& Kranzl", "2026"),  # APA 8.18: "et al." would be ambiguous
    "elmakroumcdr2026": ("El Makroum, Zwickl-Bernhard, Kranzl, \\& Auer", "2026"),
    "emhass": ("EMHASS contributors", "2026"),
    "energycharts": ("Fraunhofer ISE", "n.d."),
    "evcc14a": ("evcc", "n.d.-a"),
    "evccvehicle": ("evcc", "n.d.-b"),
    "hevner2004": ("Hevner et al.", "2004"),
    "hevner2007": ("Hevner", "2007"),
    "homeassistant_assist": ("Home Assistant", "n.d."),
    "islam2025": ("Islam et al.", "2025"),
    "jonah2026":("Jonah et al.", "2026"),
    "jung2026": ("Jung", "2026b"),
    "jungeval2026": ("Jung", "2026a"),
    "liu2025": ("Liu et al.", "2025"),
    "lu2024": ("Lu et al.", "2024"),
    "michelon2025":("Michelon et al.", "2025"),
    "bakouch2025": ("Bakouch et al.", "2025"),
    "deepseek2025": ("DeepSeek-AI", "2025"),
    "gemma2026": ("Gemma Team", "2026"),
    "liu2026": ("Liu et al.", "2026"),
    "meta2024": ("Meta", "2024"),
    "microsoft2025": ("Microsoft", "2025"),
    "murphy2026": ("Murphy \\& Martineau", "2026"),
    "nvidia2026": ("NVIDIA", "2026"),
    "qwen2026": ("Qwen Team", "2026"),
    "duan2022": ("Duan et al.", "2022"),
    "miriyev2020": ("Miriyev \\& Kovač", "2020"),
    "nvidiapai": ("NVIDIA", "n.d.-c"),
    "qu2025": ("Qu et al.", "2025"),
    "zhou2019": ("Zhou et al.", "2019"),
    "eos": ("Akkudoktor-EOS contributors", "2026"),
    "evcc": ("evcc", "2026"),
    "homeassistant": ("Open Home Foundation", "2026"),
    "openems": ("OpenEMS Association", "2026"),
    "openhab": ("openHAB Community", "2026"),
    "abstreiter2025": ("Abstreiter et al.", "2025"),
    "amd8845hs": ("AMD", "n.d.-a"),
    "amd365": ("AMD", "n.d.-b"),
    "frantar2023": ("Frantar et al.", "2023"),
    "llamacpp": ("ggml-org", "2026"),
    "lin2024": ("Lin et al.", "2024"),
    "rtx4070": ("NVIDIA", "n.d.-a"),
    "jetson": ("NVIDIA", "n.d.-b"),
    "ollama": ("Ollama", "2026"),
    "rpi5": ("Raspberry Pi Ltd.", "n.d.-a"),
    "rpiaihat2": ("Raspberry Pi Ltd.", "n.d.-b"),
    "csa2025": ("Connectivity Standards Alliance", "2025"),
    "iec2018": ("International Electrotechnical Commission", "2018"),
    "prakash2026": ("Prakash et al.", "2026"),
    "opsd2020": ("Open Power System Data", "2020"),
    "peffers2007": ("Peffers et al.", "2007"),
    "raghavan2025": ("Raghavan \\& Giridhar", "2026"),
    "ramamonjison2023": ("Ramamonjison et al.", "2023"),
    "ruhnau2019": ("Ruhnau et al.", "2019"),
    "when2heat2023": ("Ruhnau \\& Muessel", "2023"),
    "sanguinetti2025": ("Sanguinetti et al.", "2025"),
    "seal2019": ("Seal et al.", "2019"),
    "sha2001": ("Sha", "2001"),
    "tricco2018": ("Tricco et al.", "2018"),
    "tuomela2021": ("Tuomela et al.", "2021"),
    "venable2016": ("Venable et al.", "2016"),
    "wang2024": ("Wang et al.", "2024"),
    "wohlin2014":("Wohlin", "2014"),
    "xiao2024": ("Xiao et al.", "2024"),
    "yang2025": ("Yang et al.", "2025"),
    "wei2022": ("Wei et al.", "2022"),
    "yao2023": ("Yao et al.", "2023"),
    "zhang2024": ("Zhang \\& Chen", "2024"),
    "bhatt2026": ("Bhatt et al.", "2026"),
    "birkmose2025": ("Birkmose et al.", "2025"),
    "choi2025": ("Choi et al.", "2025"),
    "demirel2026": ("Demirel et al.", "2026"),
    "farzaneh2026": ("Farzaneh \\& Simeone", "2026"),
    "giudici2025": ("Giudici et al.", "2025"),
    "gupta2025": ("Gupta \\& Haider", "2025"),
    "he2025": ("He \\& Jazizadeh", "2025"),
    "huang2026": ("Huang et al.", "2026"),
    "king2024": ("King et al.", "2024"),
    "lim2026": ("Lim et al.", "2026"),
    "masood2026": ("Masood et al.", "2026"),
    "mongaillard2024": ("Mongaillard et al.", "2024"),
    "purnananda2026": ("Purnananda et al.", "2026"),
    "shioda2026": ("Shioda et al.", "2026"),
    "sommer2025": ("Sommer et al.", "2025"),
    "wu2026": ("Wu et al.", "2026"),
    "zaregarizi2026": ("Zaregarizi \\& Yavari", "2026"),
    "zhang2026": ("Zhang et al.", "2026"),
    "zhong2026": ("Zhong et al.", "2026"),
}


def paren(match: re.Match) -> str:
    keys = [k.strip() for k in match.group(1).split(",")]
    return "(" + "; ".join(f"{AUTHORS[k][0].replace(chr(92) + '&', chr(92) + '&')}, {AUTHORS[k][1]}" for k in keys) + ")"


def narrative(match: re.Match) -> str:
    name, year = AUTHORS[match.group(1).strip()]
    return f"{name.replace(chr(92) + '&', 'and')} ({year})"


def main() -> None:
    lines = (HERE / "gateway_preamble.tex").read_text(encoding="utf-8").splitlines(keepends=True)
    head = "".join(lines[: next(i for i, l in enumerate(lines) if l.startswith("\\begin{document}")) + 1])
    # Figure and table captions: only the label ("Figure 1.2.", "Table 5.1") is bold, the caption text is regular.
    for kind in ("figure", "table"):
        bold = f"\\captionsetup[{kind}]{{\n  font={{sf,small,bf}},"
        assert bold in head, f"{kind} caption setup of gateway_preamble.tex changed"
        head = head.replace(bold, f"\\captionsetup[{kind}]{{\n  font={{sf,small}},\n  labelfont=bf,")
    # Table labels end with a period like figure labels ("Table 5.1.").
    sep = "\\captionsetup[table]{\n  font={sf,small},\n  labelfont=bf,\n  labelsep=space,"
    assert sep in head, "table caption separator of gateway_preamble.tex changed"
    head = head.replace(sep, sep.replace("labelsep=space", "labelsep=period"))
    body = (HERE / "gateway_body.tex").read_text(encoding="utf-8")
    body = re.sub(r"\\parencite\{([^}]*)\}", paren, body)
    body = re.sub(r"\\textcite\{([^}]*)\}", narrative, body)
    missing = re.findall(r"\\(?:paren|text)cite\{", body)
    assert not missing, missing
    (HERE / "gateway_thesis.tex").write_text(head + body, encoding="utf-8")
    print("wrote gateway_thesis.tex")


if __name__ == "__main__":
    main()
