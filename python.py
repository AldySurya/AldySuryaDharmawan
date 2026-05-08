from PIL import Image, ImageDraw, ImageFont

# Load the satellite image
img = Image.open('/mnt/data/74ABCE14-9253-4D42-B284-80C08C47085A.jpeg')
draw = ImageDraw.Draw(img)

# Draw a circle indicating estimated land location
w, h = img.size
circle_center = (int(w*0.55), int(h*0.55))
radius = int(min(w, h)*0.12)

draw.ellipse([
    circle_center[0]-radius,
    circle_center[1]-radius,
    circle_center[0]+radius,
    circle_center[1]+radius
], outline="lime", width=8)

# Draw arrow
arrow_start = (int(w*0.45), int(h*0.35))
arrow_end = (circle_center[0], circle_center[1])
draw.line([arrow_start, arrow_end], fill="lime", width=6)

# Add text
draw.text((circle_center[0]-120, circle_center[1]-radius-40), "Perkiraan lokasi tanah", fill="lime")

# Save annotated image
output_path = "/mnt/data/annotated_lokasi_tanah.png"
img.save(output_path)

output_path
