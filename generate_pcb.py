from PIL import Image, ImageDraw

# Create a green circuit board
image = Image.new("RGB", (800, 600), "#176B3A")
draw = ImageDraw.Draw(image)

# Draw circuit board border
draw.rectangle((20, 20, 780, 580),
               outline="gold", width=4)

# Draw copper tracks
for y in [150, 250, 350, 450]:
    draw.line((60, y, 740, y),
              fill="#C49A45", width=6)

# Draw resistors
for x in [100, 250, 400, 550, 700]:
    draw.rectangle((x-30, 130, x+30, 170),
                   fill="beige", outline="black")
    draw.line((x, 130, x, 170),
              fill="brown", width=5)

# Draw capacitors
for x in [150, 350, 550]:
    draw.ellipse((x-25, 300, x+25, 350),
                 fill="blue", outline="white")

# Draw integrated circuit
draw.rectangle((300, 400, 500, 500),
               fill="black", outline="white")

draw.text((375, 445), "IC1", fill="white")

# Save the generated image
image.save("pcb_sample.png")

print("PCB image generated successfully!")