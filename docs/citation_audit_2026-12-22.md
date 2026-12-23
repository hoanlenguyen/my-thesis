# Citation Audit Report: gateway thesis

Checked 22 December 2026 on `gateway_body.tex` at commit `ea976bd`, with the ARS `academic-paper` citation-check mode. In-text citations are the `\parencite`/`\textcite` keys; `build_gateway_thesis.py` (`AUTHORS`) writes them out as author-year text. The thesis text was not changed.

Bibliographic data were checked against Crossref (journal and proceedings DOIs), DataCite (Prakash et al., When2Heat), the arXiv API (preprints) and PMLR (OptiMUS).

## Summary

| Metric | Count |
|--------|-------|
| Style | APA 7th (stated in `CLAUDE.md`) |
| Total in-text citations | 170 (82 distinct works) |
| Total reference list entries | 82 |
| Orphan in-text citations (no ref) | 0 |
| Orphan references (no in-text) | 0 |
| Attribution errors (claim-source) | Not run (no claim was checked against its source text) |
| Format errors (corrections proposed) | 33 in 7 groups (F1-F7 below) |
| Format errors (flagged for review) | 5 (R1-R5 below) |
| Missing DOIs | 2 (Sanguinetti et al., 2025; Seal et al., 2019) |
| Self-citation ratio | 0% |
| Sources from last 5 years (2022-2026) | 62% of all entries (51 of 82); 74% of dated entries (51 of 69) |

**Sound:**
- Every cited key has a reference, and every reference is cited.
- There are no hand-typed author-year citations outside the citation commands.
- The reference list is in APA order. This includes the n.d. entries placed before dated entries, and the -a/-b/-c suffixes assigned in title order.
- The 40 DOIs and arXiv IDs checked resolve to the cited work. Their authors, years, volumes, issues and pages match, except where listed below.
- The seven sources older than ten years are methodological or seminal: Sha (2001), Hevner et al. (2004), Arksey and O'Malley (2005), Hevner (2007), Peffers et al. (2007), Wohlin (2014) and Beaudin and Zareipour (2015).
- Prakash et al. (2026), an earlier open item, is confirmed. It is a Lawrence Berkeley National Laboratory report (DOI 10.20357/B74S51), and its 10 authors match.

**Not run:**
- **Claim-source check:** whether each sentence states what its source says.
- **Retraction Watch screening.**
- **OpenReview IDs:** the OpenReview API returned no record for the ICLR IDs (Frantar et al., Xiao et al., Yao et al.), so these IDs are unchecked.

## Attribution Errors (claim-source)

None recorded. This check was not run (see Summary).

## Proposed corrections (applied to the thesis on 23 December 2026)

For F6, "[Preprint]" was dropped from every arXiv entry, including the note "presented at IEEE MASS 2025" for Islam et al. (2025).

| # | Location | Error | Exact replacement |
|---|----------|-------|-------------------|
| F1 | `gateway_body.tex` lines 273, 676, 863, 1033, 1114, 1128 | APA orders several works in one parenthesis alphabetically, as in the reference list. These six are in a different order: `{sanguinetti2025,michelon2025}`, `{lu2024,belcak2025}`, `{zhou2019,qu2025}`, `{jung2026,yang2025,liu2025}`, `{ramamonjison2023,ahmaditeshnizi2024,xiao2024}`, `{seal2019,blonsky2022}` | `{michelon2025,sanguinetti2025}`, `{belcak2025,lu2024}`, `{qu2025,zhou2019}`, `{jung2026,liu2025,yang2025}`, `{ahmaditeshnizi2024,ramamonjison2023,xiao2024}`, `{blonsky2022,seal2019}` |
| F2 | Islam et al. (2025) | The DOI URL appears twice | Delete the second `\url{https://doi.org/10.48550/arXiv.2511.11624}` |
| F3 | 19 entries with a retrieval date (Akkudoktor-EOS, AMD a/b, Bundesnetzagentur, evcc a/b and 2026, Fraunhofer ISE, ggml-org, Home Assistant, NVIDIA a/b/c, Ollama, Open Home Foundation, OpenEMS, openHAB, Raspberry Pi a/b) | APA 7 writes "Retrieved Month Day, Year, from", not "Retrieved 11 December 2026, from" | For example "Retrieved December 11, 2026, from", "Retrieved November 26, 2026, from", "Retrieved November 1, 2026, from" |
| F4 | AhmadiTeshnizi et al. (2024) | The paper is published in PMLR Vol. 235. The entry gives no volume or pages and links to arXiv | `In \textit{Proceedings of the 41st International Conference on Machine Learning} (Vol. 235, pp. 577--596). PMLR. \url{https://proceedings.mlr.press/v235/ahmaditeshnizi24a.html}` |
| F5 | Belcak et al. (2025), Lu et al. (2024), Jonah et al. (2026), Sanguinetti et al. (2025), Seal et al. (2019) | These preprints use "[Preprint]. arXiv:NNNN" rather than the form the other arXiv entries use. Jonah's title is not italic. Sanguinetti and Seal link to arxiv.org/abs instead of the arXiv DOI | `\textit{Title} (arXiv:NNNN). arXiv. \url{https://doi.org/10.48550/arXiv.NNNN}`. Use 2503.21360 for Sanguinetti and 1912.06943 for Seal. Italicise "LLMs for agentic home energy management" |
| F6 | Abstreiter et al. (2025), Islam et al. (2025) vs DeepSeek-AI, Gemma Team, Liu et al. (2026), Microsoft | "[Preprint]" appears after the arXiv number in two entries and not in the other four | Use one form throughout: drop "[Preprint]" from Abstreiter, or add it to all six |
| F7 | Yao et al. (2023) | The ICLR paper is set like a journal article (venue in italics, no "In") and links to the arXiv DOI. Frantar et al. and Xiao et al. are ICLR entries in the conference form | `Yao, S., ... (2023). ReAct: Synergizing reasoning and acting in language models. In \textit{The Eleventh International Conference on Learning Representations (ICLR 2023)}. \url{https://openreview.net/forum?id=WE_vluYUL-X}`. The OpenReview ID could not be confirmed here (see R5) |

## Items flagged for review

| # | Location | Issue | Suggested action |
|---|----------|-------|------------------|
| R1 | Hevner et al. (2004) | The entry gives pages 75--105. Crossref gives 75-106 | Check the page range against JSTOR or the MIS Quarterly issue (75-105 is the range usually cited) |
| R2 | Yang et al. (2025), fifth author | The entry gives "Liu, S.". Crossref has given name "Liu", family name "Sen", which is likely a swapped Chinese name | Check the author's name on IEEE Xplore |
| R3 | BDEW (2023) | APA uses a group author's full name in the reference and gives the abbreviation at first in-text use | Optional: give the author as Bundesverband der Energie- und Wasserwirtschaft, and cite it first as "(Bundesverband der Energie- und Wasserwirtschaft [BDEW], 2023)" |
| R4 | Islam et al. (2025) | Marked "[Preprint; presented at IEEE MASS 2025]" | If the MASS 2025 proceedings version has a DOI, cite that version instead of the preprint |
| R5 | Frantar et al. (2023), Xiao et al. (2024), Yao et al. (2023) | The OpenReview IDs (tcbBPnfwxS, HobyL1B9CZ, WE_vluYUL-X) were not confirmed: the API needs a login | Open each forum link once in a browser |

## Notes

- Raghavan and Giridhar (2026): Crossref dates the paper to 2025 (published online), while the issue, 19(3), is 2026. The year 2026 is correct for the issue. The build script's key is named `raghavan2025`. That is internal only and not an error.
- Wei et al. (2022): the DOI 10.52202/068431-1800 resolves to the NeurIPS 35 proceedings, and the pages 24824-24837 match.
