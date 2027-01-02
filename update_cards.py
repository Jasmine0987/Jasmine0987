import base64

with open("assets/text-mode.png", "rb") as img_file:
    b64_str = base64.b64encode(img_file.read()).decode("utf-8")

data_uri = f"data:image/png;base64,{b64_str}"
svg_ns = "http://w3.org" + "2000/svg"
xlink_ns = "http://w3.org" + "1999/xlink"

svg_content = f'''<svg xmlns="{svg_ns}" xmlns:xlink="{xlink_ns}" width="430" height="300" viewBox="0 0 430 300" role="img" aria-label="AICTCE-Batch-7-AI-Fashion-Design-Generator-STYLESYNC- repository card">
  <title>AICTCE-Batch-7-AI-Fashion-Design-Generator-STYLESYNC- repository card</title>
  <defs>
    <clipPath id="rc">
      <rect width="430" height="300" rx="16"/>
    </clipPath>
    <clipPath id="img-clip">
      <rect x="20" y="15" width="390" height="200" rx="8"/>
    </clipPath>
  </defs>
  <g clip-path="url(#rc)">
    <rect width="430" height="300" fill="#1e2b39"/>
    <rect y="230" width="430" height="70" fill="#16212c"/>
  </g>
  <image href="{data_uri}" xlink:href="{data_uri}" x="20" y="15" width="390" height="200" preserveAspectRatio="xMidYMid meet" clip-path="url(#img-clip)"/>
  <rect x="10" y="253" width="24" height="24" rx="6" fill="#3572A5"/>
  <text x="22" y="270" text-anchor="middle" font-size="11" font-weight="800" font-family="'Trebuchet MS','Segoe UI',Verdana,Helvetica,Arial,sans-serif" fill="#ffffff">Py</text>
  <text x="42" y="271" font-size="15" font-weight="700" font-family="'Trebuchet MS','Segoe UI',Verdana,Helvetica,Arial,sans-serif" fill="#ffffff">AICTCE-Batch-7-AI-Fashion-D…</text>
  <text x="414" y="271" text-anchor="end" font-size="14" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace" fill="#8b98a8">★ 0</text>
</svg>'''

for svg_path in ["assets/card-0-dark.svg", "assets/card-0-light.svg"]:
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

print("Updated both SVGs with full namespaces!")
