import billing.tax                      # full name
from billing.tax import add_gst         # one name
from billing import tax as t            # alias

print(billing.tax.GST_RATE, add_gst(500), t.add_gst(1))
print(__name__)
