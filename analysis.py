volume=1_000_000_000
for bps in [7,10,12]:
    print(f"{bps} bp: {volume*bps/10000/1e6:.1f}m")
