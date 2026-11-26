"""

"""
import argparse
import os.path
import sys
import ROOT

sys.path.append("utils")
from style_formatter import root_colors_from_matplotlib_colormap, set_object_style

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Arguments")
    parser.add_argument("--input_file", "-i", metavar="text", default="../b0_analysis/fit/B0_mass.root",
                        help="input root file", required=False)
    parser.add_argument("--pt_min", type=int, default=None,
                        help="minimum pt", required=False)
    parser.add_argument("--pt_max", type=int, default=None,
                        help="maximum pt", required=False)
    args = parser.parse_args()

    ROOT.TH1.AddDirectory(False)
    ROOT.gStyle.SetPadRightMargin(0.035)
    ROOT.gStyle.SetPadTopMargin(0.065)
    ROOT.gStyle.SetPadLeftMargin(0.12)
    ROOT.gStyle.SetPadBottomMargin(0.12)
    ROOT.gStyle.SetOptStat(0)
    ROOT.gStyle.SetPadTickX(1)
    ROOT.gStyle.SetPadTickY(1)
    ROOT.TGaxis.SetMaxDigits(2)
    colors, _ = root_colors_from_matplotlib_colormap("tab20")

    if args.pt_min is None or args.pt_max is None:
        pt_suffix = "ptint"
    else:
        pt_suffix = f"pt{args.pt_min}_{args.pt_max}"

    bkg_names = [
        "B^{0}#rightarrow D_{s}^{#plus}#pi^{#minus}#rightarrow K^{#plus}K^{#minus}#pi^{#plus}#pi^{#minus}",
        "B_{s}^{0}#rightarrow D_{s}^{#minus}#rho^{#plus}#rightarrow D_{s}^{#minus}#pi^{#plus}[#pi^{0},#gamma]",
        "B_{s}^{0}#rightarrow D_{s}^{*#minus}#pi^{#plus}#rightarrow D_{s}^{#minus}#pi^{#plus}[#pi^{0},#gamma]",
        "#splitline{B^{0}#rightarrow D^{#minus}[#pi^{#plus},#rho^{#plus}]#rightarrow}{K^{#minus}K^{#plus}#pi^{#minus}#pi^{#plus}(#pi^{0},#gamma)}",
        "#splitline{B^{0}#rightarrow D^{#minus}[#pi^{#plus},#rho^{#plus}]#rightarrow}{#pi^{#minus}K^{#plus}#pi^{#minus}#pi^{#plus}(#pi^{0},#gamma)}",
        "#Lambda_{b}^{0}#rightarrow #kern[-0.5]{#Lambda_{c}^{#plus}}#pi^{#minus}#rightarrow pK^{#minus}#pi^{#plus}#pi^{#minus}",
        "B_{s}^{0}#rightarrow D_{s}^{#mp}K^{#pm}"
    ]
    
    infile = ROOT.TFile.Open(args.input_file, "read")

    hist_signal = infile.Get(f"signal_0_{pt_suffix}")
    set_object_style(hist_signal, color=ROOT.kAzure+4, linewidth=2, fillalpha=0.5)

    bkg_histo = []
    for i, bkg in enumerate(bkg_names):
        hist_bkg = infile.Get(f"bkg_{i}_{pt_suffix}")
        set_object_style(hist_bkg, color=colors[(i+1)*2+1], linewidth=1, fillalpha=0.4)
        bkg_histo.append(hist_bkg)

    canv = ROOT.TCanvas("canv", "", 500, 500)
    canv.cd().DrawFrame(4.98, 0.1, 5.75, hist_signal.GetMaximum() * 1.2,
                        f";#it{{M}}(D_{{s}}^{{#mp}}#pi^{{#pm}}) (GeV/#it{{c}}^{{2}});Counts")
    
    leg_corr = ROOT.TLegend(0.65, 0.16, 0.95, 0.92)
    leg_corr.SetTextSize(0.025)
    leg_corr.SetBorderSize(0)
    leg_corr.SetFillStyle(0)

    hist_signal.Draw("lsame")
    leg_corr.AddEntry(hist_signal, f"#splitline{{B_{{s}}^{{0}} signal}}{{Int. = {hist_signal.Integral()*hist_signal.GetBinWidth(1)*100:.1f}}}", "lf")
    for hist, label in zip(bkg_histo, bkg_names):
        hist.Draw("lsame")
        leg_corr.AddEntry(hist, f"#splitline{{{label}}}{{Int. = {hist.Integral()*hist.GetBinWidth(1)*100:.1f}}}", "f")

    lat = ROOT.TLatex()
    lat.SetNDC()
    lat.SetTextFont(42)
    lat.SetTextColor(ROOT.kBlack)
    lat.SetTextSize(0.04)
    if args.pt_min is None or args.pt_max is None:
        lat.DrawLatex(0.15, 0.86, "2 < #kern[-0.3]{#it{p}_{T}} < 12 GeV/#it{c}")
    else:
        lat.DrawLatex(0.15, 0.86, f"{args.pt_min} < #it{{p}}_{{T}} < {args.pt_max} GeV/#it{{c}}")

    leg_corr.Draw()

    input_path = os.path.dirname(args.input_file)
    canv.SaveAs(f"{input_path}/Corr_bkg_Bs_{pt_suffix}.pdf")
