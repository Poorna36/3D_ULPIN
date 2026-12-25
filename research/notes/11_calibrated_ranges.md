# Ranges with guaranteed coverage

**GeoConformal, Lou et al. 2024** (method sections). Split conformal prediction whose calibration errors are
weighted by distance with a Gaussian kernel. On house prices: 93.67% coverage, against at most 81% for
bootstrapping.

**GeoCRC, Lou et al. 2026** (most of the text). Calibrates each region separately and defers to experts when a
region has fewer than ceil(B/alpha - 1) past cases, which is 9 at alpha = 0.1. National calibration can meet its
average target while single regions fail badly.

**What it means for us:** M4 calibrates by group (short and tall buildings at least) and abstains when a group has
too little history. New York calibration must not be assumed to hold in Mumbai; E6 measures the drop.
