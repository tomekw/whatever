"""Offer indoor voice as a subscription."""

import sys

msg = " ".join(sys.argv[1:]) or "PLEASE BE QUIET"
print(msg[:3].lower() + msg[3:].upper(), "(free trial ends after three letters)")
