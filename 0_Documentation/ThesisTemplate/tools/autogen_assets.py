#!/usr/bin/env python3
import os
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[3]

def tex_escape(s: str) -> str:
    return (s.replace('&','\\&').replace('%','\\%').replace('#','\\#').replace('_','\\_')
            .replace('{','\\{').replace('}','\\}').replace('~','\\textasciitilde{}').replace('^','\\textasciicircum{}'))

def figs_to_tex(fig_dir: Path, title_prefix: str) -> str:
    lines = []
    if not fig_dir.exists():
        return "% No figures found"
    figs = sorted([p for p in fig_dir.iterdir() if p.suffix.lower() in {'.png','.jpg','.jpeg','.pdf','.webp'}])
    if not figs:
        return "% No figures found"
    for fp in figs:
        cap = tex_escape(fp.stem.replace('_',' ').title())
        rel = os.path.relpath(fp, (BASE / '0_Documentation' / 'ThesisTemplate'))
        rel = rel.replace('\\', '/')
        lines += [
            "\\begin{figure}[h]",
            "  \\centering",
            f"  \\includegraphics[width=0.9\\textwidth]{{{rel}}}",
            f"  \\caption{{{title_prefix}: {cap}}}",
            "  \\label{fig:" + tex_escape(fp.stem) + "}",
            "\\end{figure}",
            ""
        ]
    return "\n".join(lines)

def table_from_csv(csv_path: Path, caption: str, label: str, max_rows: int = 10) -> str:
    if not csv_path.exists():
        return f"% Table source not found: {csv_path}"
    df = pd.read_csv(csv_path).head(max_rows)
    cols = list(df.columns)
    colfmt = " | ".join(["l"] * len(cols))
    lines = [
        "\\begin{table}[h]",
        "  \\centering",
        f"  \\caption{{{tex_escape(caption)}}}",
        f"  \\label{{{tex_escape(label)}}}",
        "  \\begin{tabular}{" + colfmt + "}",
        "    \\hline",
        "    " + " & ".join(tex_escape(c) for c in cols) + " \\\\",
        "    \\hline"
    ]
    for _, row in df.iterrows():
        lines.append("    " + " & ".join(tex_escape(str(row[c])) for c in cols) + " \\\\")
    lines += ["    \\hline", "  \\end{tabular}", "\\end{table}"]
    return "\n".join(lines)

def write_tex(path: Path, content: str):
    path.write_text(content, encoding="utf-8")

def main():
    tpl_dir = BASE / "0_Documentation" / "ThesisTemplate"
    chap_dir = tpl_dir / "chapters"

    # K-ETS
    kets_figs = BASE / "1_KETS_Market_Model" / "figures"
    kets_proc = BASE / "1_KETS_Market_Model" / "processed_data"
    write_tex(chap_dir / "autogen_kets.tex",
              figs_to_tex(kets_figs, "K-ETS") + "\n\n" +
              table_from_csv(kets_proc / "kets_mock_liquidity_summary.csv",
                             "K-ETS Liquidity Summary (Mock)", "tab:kets_liquidity"))

    # VPP
    vpp_figs = BASE / "2_VPP_AI_Forecasting" / "figures"
    vpp_proc = BASE / "2_VPP_AI_Forecasting" / "processed_data"
    write_tex(chap_dir / "autogen_vpp.tex",
              figs_to_tex(vpp_figs, "VPP Scenarios") + "\n\n" +
              table_from_csv(vpp_proc / "vpp_mock_results.csv",
                             "VPP Scenario Results (Mock)", "tab:vpp_results"))

    # CBAM
    cbam_figs = BASE / "3_CBAM_Spillover_Model" / "figures"
    cbam_proc = BASE / "3_CBAM_Spillover_Model" / "processed_data"
    write_tex(chap_dir / "autogen_cbam.tex",
              figs_to_tex(cbam_figs, "CBAM") + "\n\n" +
              table_from_csv(cbam_proc / "cbam_mock_sector_summary.csv",
                             "CBAM Sector Summary (Mock)", "tab:cbam_sector_summary"))

if __name__ == "__main__":
    main()
