"""Generate a publication history."""

name = "thesis"
for suffix in ("final", "FINAL", "really", "use_this", "old"):
    name += "_" + suffix
    print(name + ".pdf")
